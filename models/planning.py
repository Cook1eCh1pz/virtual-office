from pydantic import BaseModel, Field, field_validator
from typing import List, Optional, Union


class TaskItem(BaseModel):
    id: str
    title: str
    description: str
    estimated_hours: Union[float, int, str] = 0
    dependencies: List[str] = []  # other task IDs
    priority: Union[int, str] = 1  # accepts int or string like "high", "must-have"


class UserStory(BaseModel):
    id: str
    title: str
    description: str
    acceptance_criteria: List[str] = []
    tasks: List[TaskItem]


class Epic(BaseModel):
    id: str
    title: str
    stories: List[UserStory]


class TeamAssignment(BaseModel):
    team_id: str
    team_name: str
    epics: List[str]  # epic IDs assigned to this team
    model_tier: str = "code"  # "code" = 14b, "basic" = 7b — set by planner based on task complexity


class ProjectPlan(BaseModel):
    epics: List[Epic]
    teams: List[TeamAssignment]
    sprint_count: int
    current_sprint: int = 1
