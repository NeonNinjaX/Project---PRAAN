import pandas as pd
import joblib
import os
from fastapi import APIRouter
from pydantic import BaseModel
from typing import List
import traceback 

print("--- DEBUG: Loading predict.py ---")

# --- 1. Setup ---
router = APIRouter()
MODEL_PATH = os.path.join("ml_engine", "sepsis_model.joblib")

# The 38 features in the EXACT order the model was trained on
feature_columns = [
    'HR', 'O2Sat', 'Temp', 'SBP', 'MAP', 'DBP', 'Resp', 'BaseExcess', 
    'HCO3', 'FiO2', 'pH', 'PaCO2', 'SaO2', 'AST', 'BUN', 'Alkalinephos', 
    'Calcium', 'Chloride', 'Creatinine', 'Bilirubin_direct', 'Glucose', 
    'Lactate', 'Magnesium', 'Phosphate', 'Potassium', 'Bilirubin_total', 
    'TroponinI', 'Hct', 'Hgb', 'WBC', 'Fibrinogen', 'Platelets', 'Age', 
    'Gender', 'Unit1', 'Unit2', 'HospAdmTime', 'ICULOS'
]

# Load the model
try:
    model = joblib.load(MODEL_PATH)
    print("--- DEBUG: Model loaded successfully. ---")
except Exception as e:
    print(f"--- CRITICAL ERROR: Error loading model: {e} ---")
    model = None

# --- 2. Define Data Schema (Pydantic Model) ---
class PatientData(BaseModel):
    Age: float
    Gender: float
    Unit1: float
    Unit2: float
    HospAdmTime: float
    ICULOS: int
    HR: float
    O2Sat: float
    Temp: float
    SBP: float
    MAP: float
    DBP: float
    Resp: float
    BaseExcess: float
    HCO3: float
    FiO2: float
    pH: float
    PaCO2: float
    SaO2: float
    AST: float
    BUN: float
    Alkalinephos: float
    Calcium: float
    Chloride: float
    Creatinine: float
    Bilirubin_direct: float
    Glucose: float
    Lactate: float
    Magnesium: float
    Phosphate: float
    Potassium: float
    Bilirubin_total: float
    TroponinI: float
    Hct: float
    Hgb: float
    WBC: float
    Fibrinogen: float
    Platelets: float

class PredictionResponse(BaseModel):
    patient_id: str
    sepsis_risk_6hr: float
    message: str

# --- 3. Create the Prediction Endpoint ---

@router.post("/predict", response_model=PredictionResponse)
async def predict_sepsis(patient_id: str, data: PatientData):
    if model is None:
        return {"patient_id": patient_id, "sepsis_risk_6hr": -1.0, "message": "Error: Model not loaded."}

    try:
        data_dict = data.model_dump()
        df = pd.DataFrame([data_dict])
        
        # Clean column names to match training
        df.columns = ["".join (c if c.isalnum() else "_" for c in str(x)) for x in df.columns]
        
        # Re-order columns to match training
        df = df[feature_columns] 
        
        # --- THIS IS THE FIX ---
        # Convert 'Gender' to a category, just like in training
        df['Gender'] = df['Gender'].astype('category')
        # --- END OF FIX ---

        # Make prediction
        prediction_proba = model.predict_proba(df)[0]
        sepsis_risk = float(prediction_proba[1])

        return {
            "patient_id": patient_id,
            "sepsis_risk_6hr": sepsis_risk,
            "message": "Prediction successful."
        }
    
    except Exception as e:
        print(f"--- !!! PREDICTION FAILED !!! ---")
        print(f"Error: {e}")
        traceback.print_exc() 
        return {
            "patient_id": patient_id,
            "sepsis_risk_6hr": -1.0,
            "message": f"Error during prediction: {str(e)}"
        }