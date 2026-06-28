from pydantic import BaseModel

class UserQuery(BaseModel):
    text: str

class Intent(BaseModel):
    goal: str
    current_role: str | None = None
    target_role: str | None = None
    is_memory_update: bool = False
    learned_skills: list[str] | None = None
    is_finished: bool = False

class MemoryRecord(BaseModel):
    key: str
    value: str

class PlanStep(BaseModel):
    name: str
    description: str

class Plan(BaseModel):
    steps: list[PlanStep]

class ActionResult(BaseModel):
    success: bool
    observation: str
