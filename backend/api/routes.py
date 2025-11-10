from fastapi import APIRouter
from ..models import PatientData
from ..ml.model import predict_sepsis

router = APIRouter()

@router.post("/predict")
def predict(data: PatientData):
    systolic_bp = int(data.blood_pressure.split("/")[0])
    result = predict_sepsis(data.heart_rate, data.spo2, data.respiratory_rate, systolic_bp)
    return result
