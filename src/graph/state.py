from pydantic import BaseModel
from typing import Optional


class GraphState(BaseModel):
    messages: list
    intent: Optional[str] = None
    professional_id: Optional[int] = None
    professional_name: Optional[str] = None
    patient_name: Optional[str] = None
    datetime: Optional[str] = None
    action_success: Optional[bool] = None
    action_error: Optional[str] = None
    error: Optional[str] = None
