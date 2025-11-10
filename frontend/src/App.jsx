import React, { useState, useEffect } from 'react'; // Import useState and useEffect
import PatientCard from './components/PatientCard';
import './App.css';
import { getSepsisPrediction } from './apiService'; // Import our new API function

// This is the raw data for our patients
// Note: The sepsisRisk is now 0, as a placeholder.
const initialPatientData = [
  {
    id: 'p001', name: 'Rahul Sharma', bed: 'ICU-04', age: 68,
    sepsisRisk: 0, // This will be updated by the AI
    // These are the vitals we will send to the AI
    vitals: { 
      "Age": 68.0, "Gender": 1.0, "Unit1": 1.0, "Unit2": 0.0, "HospAdmTime": -50.0, "ICULOS": 24,
      "HR": 110.0, "O2Sat": 92.0, "Temp": 38.8, "SBP": 95.0, "MAP": 62.0, "DBP": 50.0, "Resp": 22.0,
      "BaseExcess": 0.0, "HCO3": 20.0, "FiO2": 0.4, "pH": 7.3, "PaCO2": 45.0, "SaO2": 93.0, "AST": 50.0,
      "BUN": 25.0, "Alkalinephos": 80.0, "Calcium": 8.5, "Chloride": 100.0, "Creatinine": 1.4,
      "Bilirubin_direct": 0.5, "Glucose": 140.0, "Lactate": 2.2, "Magnesium": 1.8, "Phosphate": 3.5,
      "Potassium": 4.0, "Bilirubin_total": 1.0, "TroponinI": 0.1, "Hct": 38.0, "Hgb": 12.5,
      "WBC": 13.5, "Fibrinogen": 0.0, "Platelets": 200.0
    }
  },
  {
    id: 'p002', name: 'Priya Patel', bed: 'ICU-02', age: 52,
    sepsisRisk: 0, // This will be updated by the AI
    vitals: {
      "Age": 52.0, "Gender": 0.0, "Unit1": 1.0, "Unit2": 0.0, "HospAdmTime": -20.0, "ICULOS": 48,
      "HR": 75.0, "O2Sat": 98.0, "Temp": 36.8, "SBP": 120.0, "MAP": 85.0, "DBP": 70.0, "Resp": 16.0,
      "BaseExcess": 0.0, "HCO3": 24.0, "FiO2": 0.21, "pH": 7.4, "PaCO2": 40.0, "SaO2": 99.0, "AST": 20.0,
      "BUN": 15.0, "Alkalinephos": 70.0, "Calcium": 9.0, "Chloride": 105.0, "Creatinine": 0.8,
      "Bilirubin_direct": 0.2, "Glucose": 90.0, "Lactate": 1.0, "Magnesium": 2.0, "Phosphate": 3.0,
      "Potassium": 4.2, "Bilirubin_total": 0.5, "TroponinI": 0.01, "Hct": 40.0, "Hgb": 13.0,
      "WBC": 8.0, "Fibrinogen": 0.0, "Platelets": 250.0
    }
  },
  // Add more patients as you like
];

function App() {
  // Use useState to hold the list of patients
  const [patients, setPatients] = useState(initialPatientData);

  // Use useEffect to run code *once* when the component loads
  useEffect(() => {
    // This function will get predictions for all patients
    const fetchAllPredictions = async () => {
      // Go through each patient, call the API, and get the new risk
      const updatedPatients = await Promise.all(
        patients.map(async (patient) => {
          // The API needs the vitals, not the whole patient object
          const vitalsData = patient.vitals;
          
          const prediction = await getSepsisPrediction(patient.id, vitalsData);
          
          // Return a new patient object with the updated risk
          return {
            ...patient,
            sepsisRisk: prediction.sepsis_risk_6hr,
          };
        })
      );
      
      // Update the state with the new patient data
      setPatients(updatedPatients);
    };

    fetchAllPredictions();
  }, []); // The empty array [] means "run this only once on load"

  return (
    <div className="app-container">
      <header className="app-header">
        <h1 className="title">AI-SEWARS Dashboard</h1>
        <p className="subtitle">AI-Driven Sepsis Early Warning & Response System</p>
      </header>
      
      <main>
        <h2 className="ward-title">ICU Ward - Patient Monitoring (Live AI Feed)</h2>
        <div className="patient-grid">
          {patients.map(patient => (
            <PatientCard key={patient.id} patient={patient} />
          ))}
        </div>
      </main>
    </div>
  );
}

export default App;