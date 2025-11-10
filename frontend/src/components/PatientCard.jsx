import React from 'react';
import './PatientCard.css'; // Import our new CSS

// This function now returns CSS class names
const getRiskClasses = (riskScore) => {
  if (riskScore > 0.7) {
    return {
      card: 'risk-high', tag: 'tag-high',
      text: 'text-high', riskText: 'High Risk'
    };
  }
  if (riskScore > 0.3) {
    return {
      card: 'risk-medium', tag: 'tag-medium',
      text: 'text-medium', riskText: 'Medium Risk'
    };
  }
  return {
    card: 'risk-low', tag: 'tag-low',
    text: 'text-low', riskText: 'Low Risk'
  };
};

function PatientCard({ patient }) {
  const { card, tag, text, riskText } = getRiskClasses(patient.sepsisRisk);

  return (
    <div className={`patient-card ${card}`}>
      <div className="card-header">
        <h3 className="patient-name">{patient.name}</h3>
        <span className={`risk-tag ${tag}`}>{riskText}</span>
      </div>
      <p className="patient-info">Bed: {patient.bed} | Age: {patient.age}</p>

      <div className="risk-score">
        <p className="risk-label">AI 6hr Risk:</p> 
        <span className={`risk-value ${text}`}>
          {(patient.sepsisRisk * 100).toFixed(1)}%
        </span>
      </div>

      <div className="vitals-grid">
        <div className="vital-box">
          <p className="vital-label">HR</p>
          <p className="vital-value">{patient.vitals.HR}</p>
        </div>
        <div className="vital-box">
          <p className="vital-label">Temp</p>
          <p className="vital-value">{patient.vitals.Temp}°C</p>
        </div>
        <div className="vital-box">
          <p className="vital-label">MAP</p>
          <p className="vital-value">{patient.vitals.MAP}</p>
        </div>
      </div>
    </div>
  );
}
export default PatientCard;