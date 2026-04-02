# 📧 Email Triage OpenEnv

A real-world **customer support email triage** environment where an AI agent reads incoming support emails and must:
- Classify urgency (`low → critical`)
- Route to the correct department (`billing`, `technical`, `escalation`, etc.)
- Draft a professional reply
- Decide whether to escalate to a human agent

Built on the **OpenEnv** standard with full `step()` / `reset()` / `state()` API.

---

## 🌍 Environment Description

Customer support teams receive hundreds of emails daily. This environment simulates that helpdesk workflow. The AI agent must handle each email as a one-step episode, making structured triage decisions that are automatically graded.

**Why it's real-world:**
- Based on actual support scenarios (billing disputes, API outages, security reports)
- Partial credit rewards reflect real grading nuance (being one urgency level off is better than being completely wrong)
- Reply quality is assessed via keyword coverage
- Escalation logic tests multi-signal reasoning

---

## 🎯 Tasks

| Task ID | Difficulty | Description | Grading |
|---|---|---|---|
| `task_easy` | Easy | Classify urgency + route email | urgency 50%, department 50% |
| `task_medium` | Medium | Classify + route + write a reply | urgency 30%, dept 30%, reply 40% |
| `task_hard` | Hard | All of medium + escalation decision | urgency 20%, dept 20%, reply 30%, escalation 30% |

All tasks score in **[0.0, 1.0]** with partial credit.

---

## 📐 Action Space

```json
{
  "urgency": "low | medium | high | critical",
  "department": "billing | technical | general | escalation | sales",
  "reply_draft": "string (optional for easy task)",
  "escalate": true | false,
  "tags": ["tag1", "tag2"]
}
```

## 👁️ Observation Space

```json
{
  "email_id": "string",
  "subject": "string",
  "body": "string",
  "sender": "string",
  "timestamp": "ISO 8601 string",
  "attachments": ["filename.pdf"],
  "task_id": "task_easy | task_medium | task_hard",
  "task_description": "string"
}
```

---

## 🚀 Setup & Running

### Local

```bash
# Install dependencies
pip install -r requirements.txt

# Run the environment server
uvicorn main:app --host 0.0.0.0 --port 7860

# Test it
curl http://localhost:7860/health
curl -X POST http://localhost:7860/reset -H "Content-Type: application/json" -d '{"task_id": "task_easy", "seed": 42}'
```

### Docker

```bash
docker build -t email-triage-env .
docker run -p 7860:7860 \
  -e HF_TOKEN=your_token_here \
  -e MODEL_NAME=meta-llama/Meta-Llama-3-8B-Instruct \
  email-triage-env
```

### Run Inference Baseline

```bash
export API_BASE_URL="https://api-inference.huggingface.co/v1/"
export MODEL_NAME="meta-llama/Meta-Llama-3-8B-Instruct"
export HF_TOKEN="your_hf_token"
export ENV_URL="http://localhost:7860"

python inference.py
```

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| GET | `/tasks` | List all tasks |
| POST | `/reset` | Reset env, get first observation |
| POST | `/step` | Submit action, get reward |
| GET | `/state` | Get current env state |
| GET | `/docs` | Interactive Swagger UI |

---

## 🏆 Reward Function

**Easy Task:** `0.5 × urgency_score + 0.5 × department_score`

**Medium Task:** `0.3 × urgency + 0.3 × department + 0.4 × reply_quality`

**Hard Task:** `0.2 × urgency + 0.2 × department + 0.3 × reply_quality + 0.3 × escalation`

### Partial Credit Rules
- **Urgency:** Adjacent levels (e.g., predicting `high` when answer is `critical`) get 0.6 rather than 0.0
- **Department:** Exact match only
- **Reply:** Keyword coverage score (what fraction of expected topic keywords appear)
- **Escalation:** Exact match (binary correct/incorrect)

---

## 🌐 Hugging Face Spaces Deployment

1. Create a new Space at [huggingface.co/spaces](https://huggingface.co/spaces)
2. Select **Docker** as the SDK
3. Push this repository to the Space
4. Add secrets in Space Settings: `HF_TOKEN`, `MODEL_NAME`, `API_BASE_URL`
5. The Space auto-builds from `Dockerfile` and exposes port `7860`

The `README.md` header for HF Spaces:
```yaml
---
title: Email Triage OpenEnv
emoji: 📧
colorFrom: blue
colorTo: green
sdk: docker
pinned: false
---
```

---

## 📋 Pre-Submission Checklist

- [x] HF Space deploys — responds to `/health` with 200
- [x] `openenv.yaml` is valid with typed models
- [x] `step()`, `reset()`, `state()` endpoints implemented
- [x] Dockerfile builds successfully
- [x] `inference.py` runs without error and produces scores
- [x] 3 tasks with graders, all scores in [0.0, 1.0]
- [x] `API_BASE_URL`, `MODEL_NAME`, `HF_TOKEN` variables defined
- [x] OpenAI client used for all LLM calls
- [x] `[START]`, `[STEP]`, `[END]` log format emitted

---

## 📁 Project Structure

```
openenv-email-triage/
├── main.py                  # FastAPI app (entry point)
├── inference.py             # Baseline inference script
├── openenv.yaml             # OpenEnv spec
├── Dockerfile               # Container definition
├── requirements.txt
├── README.md
├── env/
│   ├── __init__.py
│   ├── models.py            # Typed Pydantic models
│   ├── data.py              # Email dataset with ground truth
│   └── environment.py       # Core environment logic
└── graders/
    ├── __init__.py
    └── graders.py           # Task graders (easy/medium/hard)
```
=======
# ai-customer-support
>>>>>>> a73c24a9ca171bbddec6314e72a962f2105cd3c4
