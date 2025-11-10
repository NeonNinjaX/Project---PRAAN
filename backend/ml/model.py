def calculate_risk(data):
    # Simple Dummy Risk Logic (We will replace with real ML later)
    score = 0

    if data.heart_rate > 100:
        score += 1
    if data.spo2 < 94:
        score += 1
    if data.respiratory_rate > 22:
        score += 1

    # Blood pressure check (e.g., "120/80")
    try:
        systolic = int(data.blood_pressure.split("/")[0])
        if systolic > 140:
            score += 1
    except:
        pass

    if score == 0:
        return {"risk_level": "Low", "advice": "Patient is stable ✅"}
    elif score == 1 or score == 2:
        return {"risk_level": "Moderate", "advice": "Monitor patient closely ⚠️"}
    else:
        return {"risk_level": "High", "advice": "Immediate medical attention required 🚨"}
