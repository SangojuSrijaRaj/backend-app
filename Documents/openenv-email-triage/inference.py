"""
inference.py — Baseline inference script for the Email Triage OpenEnv environment.

Uses OpenAI client to interact with the LLM and emits structured stdout logs
in the required [START] / [STEP] / [END] format for automated evaluation.

Environment variables required:
  API_BASE_URL  - The API endpoint for the LLM
  MODEL_NAME    - The model identifier to use
  HF_TOKEN      - Your Hugging Face / API key
"""

import os
import json
import sys
import time
import requests
from openai import OpenAI

# ── Configuration ─────────────────────────────────────────────────────────────
API_BASE_URL = os.environ.get("API_BASE_URL", "https://api-inference.huggingface.co/v1/")
MODEL_NAME   = os.environ.get("MODEL_NAME", "meta-llama/Meta-Llama-3-8B-Instruct")
HF_TOKEN     = os.environ.get("HF_TOKEN", "")
ENV_URL      = os.environ.get("ENV_URL", "http://localhost:7860")

client = OpenAI(
    base_url=API_BASE_URL,
    api_key=HF_TOKEN,
)

TASK_IDS = ["task_easy", "task_medium", "task_hard"]


# ── Helpers ───────────────────────────────────────────────────────────────────

def env_reset(task_id: str, seed: int = 42) -> dict:
    resp = requests.post(f"{ENV_URL}/reset", json={"task_id": task_id, "seed": seed}, timeout=30)
    resp.raise_for_status()
    return resp.json()


def env_step(action: dict) -> dict:
    resp = requests.post(f"{ENV_URL}/step", json={"action": action}, timeout=30)
    resp.raise_for_status()
    return resp.json()


def build_prompt(obs: dict, task_id: str) -> str:
    return f"""You are an expert customer support triage agent.

You will read one incoming customer support email and respond with a JSON action object.

TASK: {obs['task_description']}

EMAIL:
Subject: {obs['subject']}
From: {obs['sender']}
Date: {obs['timestamp']}
Attachments: {obs.get('attachments', [])}

Body:
{obs['body']}

Respond with ONLY a valid JSON object with these fields:
{{
  "urgency": "<low|medium|high|critical>",
  "department": "<billing|technical|general|escalation|sales>",
  "reply_draft": "<your professional reply to the customer, or null if not needed>",
  "escalate": <true|false>,
  "tags": ["<tag1>", "<tag2>"]
}}

Rules:
- urgency: how urgent is this email? low=general question, medium=billing/minor issue, high=broken feature, critical=data breach/legal/cancellation threat
- department: billing=invoice/payment, technical=bugs/API, general=feedback/info, escalation=legal/security/angry VIP, sales=upgrade/pricing
- reply_draft: for medium and hard tasks write a professional, empathetic reply. For easy tasks you may set to null.
- escalate: set true only for critical situations (security issues, legal threats, long-unresolved VIP issues)
- tags: 2-4 relevant short tags

Respond with ONLY the JSON, no markdown, no explanation."""


def call_llm(prompt: str) -> dict:
    """Call LLM and parse JSON action."""
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "You are a customer support triage expert. Always respond with valid JSON only."},
            {"role": "user", "content": prompt},
        ],
        max_tokens=600,
        temperature=0.2,
    )
    raw = response.choices[0].message.content.strip()

    # Strip markdown fences if present
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    raw = raw.strip()

    return json.loads(raw)


# ── Main inference loop ───────────────────────────────────────────────────────

def run_task(task_id: str, seed: int = 42) -> dict:
    obs = env_reset(task_id=task_id, seed=seed)
    email_id = obs["email_id"]

    print(json.dumps({
        "event": "[START]",
        "task_id": task_id,
        "email_id": email_id,
        "subject": obs["subject"],
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }))

    prompt = build_prompt(obs, task_id)
    action = call_llm(prompt)

    # Ensure required fields with safe defaults
    action.setdefault("urgency", "low")
    action.setdefault("department", "general")
    action.setdefault("reply_draft", None)
    action.setdefault("escalate", False)
    action.setdefault("tags", [])

    result = env_step(action)
    reward = result["reward"]
    info = result.get("info", {})

    print(json.dumps({
        "event": "[STEP]",
        "task_id": task_id,
        "email_id": email_id,
        "action": action,
        "reward": reward,
        "done": result["done"],
        "grader_details": info.get("grader_details", {}),
    }))

    print(json.dumps({
        "event": "[END]",
        "task_id": task_id,
        "email_id": email_id,
        "final_reward": reward,
        "status": "success",
    }))

    return {"task_id": task_id, "reward": reward}


def main():
    print(json.dumps({
        "event": "[START]",
        "run": "baseline_inference",
        "model": MODEL_NAME,
        "env_url": ENV_URL,
        "tasks": TASK_IDS,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }))

    scores = []
    for task_id in TASK_IDS:
        try:
            result = run_task(task_id, seed=42)
            scores.append(result)
        except Exception as e:
            print(json.dumps({
                "event": "[STEP]",
                "task_id": task_id,
                "error": str(e),
                "reward": 0.0,
            }))
            print(json.dumps({
                "event": "[END]",
                "task_id": task_id,
                "final_reward": 0.0,
                "status": "error",
                "error": str(e),
            }))
            scores.append({"task_id": task_id, "reward": 0.0})

    avg = round(sum(s["reward"] for s in scores) / len(scores), 4)

    print(json.dumps({
        "event": "[END]",
        "run": "baseline_inference",
        "scores": scores,
        "average_reward": avg,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }))

    # Exit non-zero if all scores are 0
    if avg == 0.0:
        sys.exit(1)


if __name__ == "__main__":
    main()
