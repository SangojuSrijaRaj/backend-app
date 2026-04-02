"""
FastAPI application exposing the OpenEnv Email Triage environment.
Endpoints: POST /reset, POST /step, GET /state, GET /tasks, GET /health
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from env.models import (
    ResetRequest, StepRequest, EmailObservation,
    StepResult, StateResponse, TaskListResponse
)
from env.environment import EmailTriageEnv

app = FastAPI(
    title="Email Triage OpenEnv",
    description=(
        "A real-world customer support email triage environment. "
        "An AI agent reads incoming emails and must classify urgency, "
        "assign department, draft replies, and escalate when needed."
    ),
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Single shared environment instance
env = EmailTriageEnv()


@app.get("/health")
def health():
    """Health check — returns 200 with status."""
    return {"status": "ok", "environment": "email-triage-env", "version": "1.0.0"}


@app.post("/reset", response_model=EmailObservation)
def reset(request: ResetRequest = None):
    """
    Reset the environment and return the initial observation.
    Optionally specify a task_id and/or seed for reproducibility.
    """
    if request is None:
        request = ResetRequest()
    obs = env.reset(task_id=request.task_id, seed=request.seed)
    return obs


@app.post("/step", response_model=StepResult)
def step(request: StepRequest):
    """
    Execute one action in the environment.
    Returns (observation, reward, done, info).
    """
    try:
        result = env.step(request.action)
        return result
    except RuntimeError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/state", response_model=StateResponse)
def state():
    """Return current environment state without advancing it."""
    return env.state()


@app.get("/tasks", response_model=TaskListResponse)
def tasks():
    """List all available tasks with descriptions and difficulty levels."""
    return EmailTriageEnv.list_tasks()


@app.get("/")
def root():
    """Root endpoint — links to docs."""
    return {
        "message": "Email Triage OpenEnv is running.",
        "docs": "/docs",
        "health": "/health",
        "tasks": "/tasks",
    }
