"""
Typed Pydantic models for the Email Triage OpenEnv environment.
"""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from enum import Enum


class UrgencyLevel(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"
    critical = "critical"


class Department(str, Enum):
    billing = "billing"
    technical = "technical"
    general = "general"
    escalation = "escalation"
    sales = "sales"


class EmailObservation(BaseModel):
    email_id: str = Field(..., description="Unique identifier for the email")
    subject: str = Field(..., description="Email subject line")
    body: str = Field(..., description="Full email body text")
    sender: str = Field(..., description="Sender email address")
    timestamp: str = Field(..., description="ISO 8601 timestamp of email receipt")
    attachments: List[str] = Field(default_factory=list, description="List of attachment filenames")
    task_id: str = Field(..., description="Current task identifier")
    task_description: str = Field(..., description="Description of what the agent must do")


class AgentAction(BaseModel):
    urgency: UrgencyLevel = Field(..., description="Classified urgency level")
    department: Department = Field(..., description="Department to route to")
    reply_draft: Optional[str] = Field(None, description="Draft reply to customer")
    escalate: bool = Field(False, description="Whether to escalate to human agent")
    tags: List[str] = Field(default_factory=list, description="Relevant tags")


class StepResult(BaseModel):
    observation: EmailObservation
    reward: float = Field(..., ge=0.0, le=1.0, description="Reward for this step")
    done: bool = Field(..., description="Whether the episode is complete")
    info: Dict[str, Any] = Field(default_factory=dict, description="Debug info")


class ResetRequest(BaseModel):
    task_id: Optional[str] = Field(None, description="Specific task to start, or None for random")
    seed: Optional[int] = Field(None, description="Random seed for reproducibility")


class StepRequest(BaseModel):
    action: AgentAction


class StateResponse(BaseModel):
    current_observation: Optional[EmailObservation]
    current_task_id: Optional[str]
    step_count: int
    total_reward: float
    done: bool


class TaskInfo(BaseModel):
    id: str
    name: str
    description: str
    difficulty: str
    score_range: List[float]


class TaskListResponse(BaseModel):
    tasks: List[TaskInfo]
