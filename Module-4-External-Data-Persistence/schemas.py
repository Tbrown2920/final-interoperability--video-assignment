# schemas.py
import datetime
from pydantic import BaseModel, Field

class ClinicalDataCreate(BaseModel):
    patient_name: str = Field(..., json_schema_extra={"example": "John Doe"})
    age: int = Field(..., ge=0, le=120, json_schema_extra={"example": 45})
    diagnosis: str = Field(..., json_schema_extra={"example": "Hypertension"})
    
    # Standardizing your 3 custom clinical parameters
    blood_pressure: str = Field(..., json_schema_extra={"example": "120/80"})
    heart_rate: int = Field(..., ge=30, le=250, json_schema_extra={"example": 72})
    notes: str = Field("", json_schema_extra={"example": "Patient stable"})

class ClinicalDataRead(ClinicalDataCreate):
    id: int
    recorded_at: datetime.datetime

    class Config:
        from_attributes = True
