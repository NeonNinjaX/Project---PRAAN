from pydantic import BaseModel

class PatientData(BaseModel):
    heart_rate: int
    spo2: int
    respiratory_rate: int
    blood_pressure: str
