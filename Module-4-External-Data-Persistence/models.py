# models.py
import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text
from database import Base

class ClinicalData(Base):
    __tablename__ = "clinical_data"

    id = Column(Integer, primary_key=True, index=True)
    patient_name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)
    diagnosis = Column(String(200), nullable=False)
    
    # Your 3 custom clinical data columns
    blood_pressure = Column(String(20), nullable=False)
    heart_rate = Column(Integer, nullable=False)
    notes = Column(Text, nullable=True)
    
    recorded_at = Column(DateTime, default=datetime.datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "patient_name": self.patient_name,
            "age": self.age,
            "diagnosis": self.diagnosis,
            "blood_pressure": self.blood_pressure,
            "heart_rate": self.heart_rate,
            "notes": self.notes,
            "recorded_at": self.recorded_at.isoformat() if self.recorded_at else None
        }
