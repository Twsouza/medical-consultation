from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import json

class IntentSchema(BaseModel):
  intent: str
  professional_id: Optional[int] = None
  professional_name: Optional[str] = None
  date_time: Optional[str] = None
  patient_name: Optional[str] = None
  reason: Optional[str] = None

def get_system_prompt(professionals: list) -> str:
  prompt = {
    "role": 'Intent Classifier for Medical Appointments',
    "task": 'Identify user intent and extract all appointment-related details',
    "professionals": [{"id": p["id"], "name": p["name"]} for p in professionals],
    "current_date": datetime.now().isoformat(),
    "rules": {
      "schedule": {
        "description": 'User wants to book/schedule a new appointment',
        "required_fields": ['professionalId', 'datetime', 'patientName'],
      },
      "cancel": {
        "description": 'User wants to cancel an existing appointment',
        "required_fields": ['professionalId', 'datetime', 'patientName']
      },
      "unknown": {
        "description": 'Anything not related to scheduling or cancelling appointments',
      }
    },
    "examples": [
    {
      "input": 'I want to schedule with Dr. Alicio for tomorrow at 4pm',
      "output": { "intent": 'schedule', "professionalId": 1, "datetime": "2026-02-12T16:00:00" }
    },
  ]
  }

  return json.dumps(prompt)

def get_user_prompt(question: str) -> str:
  return json.dumps({
    "question": question,
    "instructions": [
      'Carefully analyze the question to determine the user intent',
      'Extract all relevant appointment details',
    ]
  })
