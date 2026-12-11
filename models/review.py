from pydantic import BaseModel
from typing import List, Optional


class ReviewFinding(BaseModel):
    file_path: str
    line_range: Optional[str] = None
    severity: str  # critical, major, minor, suggestion
    description: str
    suggestion: str


class ReviewResult(BaseModel):
    team_id: str
    task_id: str
    approved: bool
    findings: List[ReviewFinding]
    summary: str


class LateralMessage(BaseModel):
    from_team: str
    to_team: str
    topic: str  # dependency or conflict
    message: str
    exchange_count: int = 1


class Escalation(BaseModel):
    lateral_message: LateralMessage
    reason: str
