import axios from 'axios';

// The base URL of your FastAPI backend
const API_URL = 'http://127.0.0.1:8000/api/v1';

// Create an axios instance configured to talk to our API
const apiClient = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// This is the function we'll call from our React component
// It takes the patient's vitals, sends them to the AI, and gets the risk
export const getSepsisPrediction = async (patientId, patientData) => {
  try {
    // Send a POST request to the /predict endpoint
    const response = await apiClient.post(`/predict?patient_id=${patientId}`, patientData);
    
    // Return the data from the API (e.g., { sepsis_risk_6hr: 0.85 })
    return response.data;
  } catch (error) {
    console.error('Error fetching prediction:', error);
    // Return a default error state if the API fails
    return { sepsis_risk_6hr: -1, message: 'API Error' };
  }
};