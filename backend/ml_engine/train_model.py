import pandas as pd
import os
import joblib # Used to save our trained model
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, roc_auc_score
import lightgbm as lgb

print("--- Model Training Script Starting ---")

# --- Define Paths ---
# We are in backend/ml_engine/train_model.py
# The data is in backend/data/processed_sepsis_data.csv
PROCESSED_DATA_PATH = os.path.join("data", "processed_sepsis_data.csv")
MODEL_SAVE_PATH = os.path.join("ml_engine", "sepsis_model.joblib")

# --- 1. Load Data ---
print(f"Loading data from {PROCESSED_DATA_PATH}...")
try:
    df = pd.read_csv(PROCESSED_DATA_PATH)
except FileNotFoundError:
    print(f"ERROR: Processed data file not found at {PROCESSED_DATA_PATH}")
    print("Please run preprocess.py first!")
    exit()

print(f"Data loaded. Shape: {df.shape}")

# --- 2. Create the 6-Hour Early Warning Target ---
# This is our "secret sauce" for the SIH project.
# We group by patient, then shift the 'SepsisLabel' UP by 6 rows (6 hours).
# So, the label for Hour 10 is 'Did sepsis happen at Hour 16?'
print("Creating 6-hour early warning target...")
df['target'] = df.groupby('patient_id')['SepsisLabel'].shift(-6)

# This shift creates NaNs for the last 6 hours of each patient.
# We must drop these rows as we can't use them for training.
df = df.dropna(subset=['target'])

# Convert our new target to integer (0 or 1)
df['target'] = df['target'].astype(int)

print("Target variable 'target' created.")

# --- 3. Define Features (X) and Target (y) ---
# Our features are all the columns *except* the ones we don't want the model to see.
# We drop 'patient_id' (just an identifier)
# We drop 'SepsisLabel' (the original label, we're using 'target' now)
# We drop 'target' (this is our y, not an x)
features_to_drop = ['patient_id', 'SepsisLabel', 'target']
X = df.drop(columns=features_to_drop)
y = df['target']

# Handle potential categorical features (like Gender)
# LightGBM can handle this, but it's good practice
if 'Gender' in X.columns:
    X['Gender'] = X['Gender'].astype('category')
    
# Clean feature names (LightGBM doesn't like special chars in names)
X.columns = ["".join (c if c.isalnum() else "_" for c in str(x)) for x in X.columns]
    
print(f"Features (X) shape: {X.shape}")
print(f"Target (y) shape: {y.shape}")

# --- 4. Split Data into Training and Testing Sets ---
print("Splitting data into training and testing sets...")
# We save 20% of the data to test the model's performance
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
# 'stratify=y' ensures both train and test sets have a similar
# proportion of sepsis cases, which is very important.

# --- 5. Train the LightGBM Model ---
print("Training the LightGBM model...")
# We use 'is_unbalance=True' because most
# hours are NOT sepsis. This tells the model to pay
# extra attention to the rare sepsis cases.
model = lgb.LGBMClassifier(is_unbalance=True, random_state=42)

model.fit(X_train, y_train)
print("Model training complete.")

# --- 6. Evaluate the Model ---
print("\n--- Model Evaluation ---")
y_pred_proba = model.predict_proba(X_test)[:, 1] # Get probabilities
y_pred = model.predict(X_test) # Get 0/1 predictions

# AUROC is our main SIH metric (as per your plan)
auroc = roc_auc_score(y_test, y_pred_proba)
print(f"✅ Model AUROC: {auroc:.4f}")

# Classification report shows precision and recall
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# --- 7. Save the Trained Model ---
print(f"Saving model to {MODEL_SAVE_PATH}...")
joblib.dump(model, MODEL_SAVE_PATH)
print("--- Model saved. Script finished. ---")

if __name__ == "__main__":
    # This just ensures the script runs
    pass