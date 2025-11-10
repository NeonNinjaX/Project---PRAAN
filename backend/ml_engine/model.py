# backend/ml/model.py

import numpy as np

# This is a temporary mock model (we replace later)
def predict_sepsis(heart_rate, spo2, respiratory_rate, systolic_bp):
    score = 0

    if heart_rate > 100: score += 1
    if spo2 < 92: score += 1
    if respiratory_rate > 22: score += 1
    if systolic_bp > 140: score += 1

    if score >= 3:
        return {"risk": "HIGH", "advice": "Immediate medical evaluation required."}
    elif score == 2:
        return {"risk": "MODERATE", "advice": "Monitor closely and retest soon."}
    else:
        return {"risk": "LOW", "advice": "Patient vitals stable."}
