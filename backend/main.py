from fastapi import FastAPI
from api import predict  # Import our predict.py file
import uvicorn

# NEW: Import the CORS middleware
from fastapi.middleware.cors import CORSMiddleware

# Create the main FastAPI application instance
app = FastAPI(
    title="AI-SEWARS: Sepsis Early Warning API",
    description="An API to predict 6-hour sepsis risk in hospital patients.",
    version="1.0.0"
)

# --- THIS IS THE FIX ---
# Define the "origins" (addresses) that are allowed to talk to our API
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:5174",  # <-- ADD THIS LINE
    "http://127.0.0.1:5174", # <-- ADD THIS LINE (just in case)
]

# Add the CORS middleware to our app
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # Allow only the origins in our list
    allow_credentials=True,
    allow_methods=["*"],    # Allow all methods (GET, POST, etc.)
    allow_headers=["*"],    # Allow all headers
)
# --- END OF FIX ---


# Include the router from api/predict.py
app.include_router(predict.router, prefix="/api/v1", tags=["Sepsis Prediction"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the AI-SEWARS API. Go to /docs to see the endpoints."}

if __name__ == "__main__":
    # This message is NEW
    print("--- Starting FastAPI Server with CORS enabled ---")
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)