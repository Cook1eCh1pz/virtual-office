from pydantic import BaseModel, Field
from typing import List, Optional


class FunctionalRequirement(BaseModel):
    id: str
    description: str
    priority: str = Field(description="must-have | should-have | nice-to-have")
    acceptance_criteria: List[str]


class NonFunctionalRequirement(BaseModel):
    id: str
    category: str  # performance, security, scalability, etc.
    description: str


class RequirementsDoc(BaseModel):
    project_name: str
    summary: str
    functional_requirements: List[FunctionalRequirement]
    non_functional_requirements: List[NonFunctionalRequirement]
    assumptions: List[str]
    open_questions: List[str]
    tech_constraints: Optional[List[str]] = []
    references: Optional[List[str]] = []
