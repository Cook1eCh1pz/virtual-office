from pydantic import BaseModel
from typing import List, Optional
from enum import Enum


class GateDecision(str, Enum):
    APPROVE = "approve"
    REVISE = "revise"
    HALT = "halt"


class ChangeRequest(BaseModel):
    description: str
    priority: str
    affected_requirements: List[str] = []


class GateResult(BaseModel):
    gate_name: str
    sprint_number: int
    decision: GateDecision
    summary: str
    change_requests: List[ChangeRequest] = []
    feedback: Optional[str] = None
