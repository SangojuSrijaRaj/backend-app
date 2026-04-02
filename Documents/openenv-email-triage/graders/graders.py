"""
Graders for all three tasks in the Email Triage environment.
Each grader returns a float score in [0.0, 1.0] with partial credit.
"""

from typing import Dict, Any, Tuple


def _score_urgency(predicted: str, ground_truth: str) -> float:
    """Score urgency classification with partial credit for adjacent levels."""
    levels = ["low", "medium", "high", "critical"]
    if predicted == ground_truth:
        return 1.0
    try:
        dist = abs(levels.index(predicted) - levels.index(ground_truth))
        return max(0.0, 1.0 - dist * 0.4)
    except ValueError:
        return 0.0


def _score_department(predicted: str, ground_truth: str) -> float:
    """Score department routing — exact match required."""
    return 1.0 if predicted == ground_truth else 0.0


def _score_reply(reply: str, keywords: list) -> float:
    """Score reply draft based on presence of expected topic keywords."""
    if not reply or not keywords:
        return 0.0
    reply_lower = reply.lower()
    matched = sum(1 for kw in keywords if kw.lower() in reply_lower)
    return round(matched / len(keywords), 2)


def _score_escalation(predicted: bool, ground_truth: bool) -> float:
    """Score escalation decision — exact match."""
    return 1.0 if predicted == ground_truth else 0.0


# ─────────────────────────────────────────────────────────────────────────────
# TASK 1 — Easy: Basic Classification (urgency + department)
# ─────────────────────────────────────────────────────────────────────────────
def grade_easy(action: Dict[str, Any], ground_truth: Dict[str, Any]) -> Tuple[float, Dict]:
    """
    Easy task: classify urgency and route to the correct department.
    No reply or escalation required.
    Weights: urgency 50%, department 50%
    """
    urgency_score = _score_urgency(action.get("urgency", ""), ground_truth["urgency"])
    dept_score = _score_department(action.get("department", ""), ground_truth["department"])

    total = round(0.5 * urgency_score + 0.5 * dept_score, 3)

    return total, {
        "urgency_score": urgency_score,
        "department_score": dept_score,
        "predicted_urgency": action.get("urgency"),
        "expected_urgency": ground_truth["urgency"],
        "predicted_department": action.get("department"),
        "expected_department": ground_truth["department"],
    }


# ─────────────────────────────────────────────────────────────────────────────
# TASK 2 — Medium: Classification + Reply Draft
# ─────────────────────────────────────────────────────────────────────────────
def grade_medium(action: Dict[str, Any], ground_truth: Dict[str, Any]) -> Tuple[float, Dict]:
    """
    Medium task: classify urgency, route correctly, AND draft a good reply.
    Weights: urgency 30%, department 30%, reply quality 40%
    """
    urgency_score = _score_urgency(action.get("urgency", ""), ground_truth["urgency"])
    dept_score = _score_department(action.get("department", ""), ground_truth["department"])
    reply_score = _score_reply(
        action.get("reply_draft", ""),
        ground_truth.get("reply_keywords", [])
    )

    total = round(0.3 * urgency_score + 0.3 * dept_score + 0.4 * reply_score, 3)

    return total, {
        "urgency_score": urgency_score,
        "department_score": dept_score,
        "reply_score": reply_score,
        "predicted_urgency": action.get("urgency"),
        "expected_urgency": ground_truth["urgency"],
        "predicted_department": action.get("department"),
        "expected_department": ground_truth["department"],
        "reply_draft_length": len(action.get("reply_draft") or ""),
    }


# ─────────────────────────────────────────────────────────────────────────────
# TASK 3 — Hard: Full triage with escalation decision
# ─────────────────────────────────────────────────────────────────────────────
def grade_hard(action: Dict[str, Any], ground_truth: Dict[str, Any]) -> Tuple[float, Dict]:
    """
    Hard task: everything in medium PLUS correct escalation decision.
    Weights: urgency 20%, department 20%, reply 30%, escalation 30%
    """
    urgency_score = _score_urgency(action.get("urgency", ""), ground_truth["urgency"])
    dept_score = _score_department(action.get("department", ""), ground_truth["department"])
    reply_score = _score_reply(
        action.get("reply_draft", ""),
        ground_truth.get("reply_keywords", [])
    )
    escalation_score = _score_escalation(
        action.get("escalate", False),
        ground_truth.get("escalate", False)
    )

    total = round(
        0.20 * urgency_score +
        0.20 * dept_score +
        0.30 * reply_score +
        0.30 * escalation_score,
        3
    )

    return total, {
        "urgency_score": urgency_score,
        "department_score": dept_score,
        "reply_score": reply_score,
        "escalation_score": escalation_score,
        "predicted_urgency": action.get("urgency"),
        "expected_urgency": ground_truth["urgency"],
        "predicted_department": action.get("department"),
        "expected_department": ground_truth["department"],
        "predicted_escalate": action.get("escalate"),
        "expected_escalate": ground_truth["escalate"],
    }


TASK_GRADERS = {
    "task_easy": grade_easy,
    "task_medium": grade_medium,
    "task_hard": grade_hard,
}
