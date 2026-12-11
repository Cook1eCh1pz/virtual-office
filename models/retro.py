from pydantic import BaseModel, Field
from typing import List, Optional


class TaskMetrics(BaseModel):
    task_id: str
    title: str
    estimated_hours: float
    actual_outcome: str  # completed, partial, failed
    on_critical_path: bool = False


class CostMetrics(BaseModel):
    total_input_tokens: int = 0
    total_output_tokens: int = 0
    estimated_cost_usd: float = 0.0
    cost_per_agent: dict = Field(default_factory=dict)


class BottleneckAnalysis(BaseModel):
    agent_role: str
    issue: str
    recommendation: str


class CPMAnalysis(BaseModel):
    critical_path: List[str]  # task IDs on critical path
    total_critical_path_duration: float
    slack_tasks: List[str]  # tasks with slack time


class SprintRetro(BaseModel):
    sprint_number: int
    tasks_completed: int
    tasks_failed: int
    cost_metrics: CostMetrics
    bottlenecks: List[BottleneckAnalysis]
    cpm_analysis: Optional[CPMAnalysis] = None
    improvements: List[str]
    lessons_learned: List[str]
