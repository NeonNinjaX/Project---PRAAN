print("--- DEBUG: Script is starting. ---")

try:
    import os
    print("--- DEBUG: 'os' imported successfully. ---")
    
    import pandas as pd
    print("--- DEBUG: 'pandas' imported successfully. ---")
    
    import numpy as np
    print("--- DEBUG: 'numpy' imported successfully. ---")
    
    from tqdm import tqdm
    print("--- DEBUG: 'tqdm' imported successfully. ---")

except ImportError as e:
    print(f"--- !!! IMPORT ERROR !!! ---")
    print(f"Failed to import a library: {e}")
    print("Please run: pip install pandas numpy tqdm")
    exit() # Stop the script

# --- Define our data paths ---
# We are in the 'backend' folder.
# The data is in 'backend/data/training_setA/training_setA'
DATA_DIR = os.path.join("data", "training_setA", "training_setA")
PROCESSED_DATA_PATH = os.path.join("data", "processed_sepsis_data.csv")

print(f"--- DEBUG: Paths are defined. ---")
print(f"--- DEBUG: Will look for data in: {DATA_DIR} ---")


def process_patient_file(file_path):
    """
    Loads one patient file, fills NaN values, and returns a DataFrame.
    """
    try:
        df = pd.read_csv(file_path, sep='|')
        
        VITALS = ['HR', 'O2Sat', 'Temp', 'SBP', 'MAP', 'DBP', 'Resp']
        LABS = ['BaseExcess', 'HCO3', 'FiO2', 'pH', 'PaCO2', 'SaO2', 'AST', 'BUN',
                'Alkalinephos', 'Calcium', 'Chloride', 'Creatinine', 'Bilirubin_direct',
                'Glucose', 'Lactate', 'Magnesium', 'Phosphate', 'Potassium',
                'Bilirubin_total', 'TroponinI', 'Hct', 'Hgb', 'WBC',
                'Fibrinogen', 'Platelets']
        DEMOGRAPHICS = ['Age', 'Gender', 'Unit1', 'Unit2', 'HospAdmTime', 'ICULOS']
        
        df[VITALS + DEMOGRAPHICS] = df[VITALS + DEMOGRAPHICS].ffill()
        df[LABS] = df[LABS].fillna(0)
        df = df.bfill()
        df = df.fillna(0)
        return df
    except Exception as e:
        # This might print a lot, but it's for debugging
        # print(f"Error processing file {os.path.basename(file_path)}: {e}") 
        return None

def preprocess_data():
    """
    Loads all patient files, processes them, and saves to a single CSV.
    """
    print(f"--- Starting Preprocessing Function ---")
    
    try:
        if not os.path.isdir(DATA_DIR):
            print(f"--- !!! ERROR !!! ---")
            print(f"The data directory does not exist.")
            print(f"I was looking for: {os.path.abspath(DATA_DIR)}")
            print("Please check your folder structure. It should be: backend/data/training_setA/training_setA")
            return

        print(f"--- DEBUG: Data directory found. Listing files... ---")
        all_files = [f for f in os.listdir(DATA_DIR) if f.endswith('.psv')]
        
        if not all_files:
            print(f"--- !!! ERROR !!! ---")
            print(f"ERROR: No .psv files found in {DATA_DIR}.")
            print("The folder is empty or the path is wrong.")
            return
            
    except Exception as e:
        print(f"--- !!! CRITICAL ERROR !!! ---")
        print(f"An error occurred while trying to list files: {e}")
        return

    print(f"Found {len(all_files)} patient files to process.")
    
    all_patient_data = []
    
    for file_name in tqdm(all_files, desc="Processing files"):
        file_path = os.path.join(DATA_DIR, file_name)
        patient_df = process_patient_file(file_path)
        
        if patient_df is not None:
            patient_id = file_name.split('.')[0]
            patient_df['patient_id'] = patient_id
            all_patient_data.append(patient_df)
            
    if not all_patient_data:
        print("No data was processed. Exiting.")
        return

    print("\nCombining all patient data into one large DataFrame...")
    final_df = pd.concat(all_patient_data, ignore_index=True)
    
    # Reorder columns
    cols_to_front = ['patient_id', 'SepsisLabel']
    other_cols = [c for c in final_df.columns if c not in cols_to_front]
    final_df = final_df[cols_to_front + other_cols]

    print(f"Saving processed data to: {os.path.abspath(PROCESSED_DATA_PATH)}")
    final_df.to_csv(PROCESSED_DATA_PATH, index=False)
    
    print("\n--- Preprocessing Complete! ---")
    print(f"Final dataset shape: {final_df.shape}")
    print(f"Saved to {PROCESSED_DATA_PATH}")


# --- This is the part that runs ---
print("--- DEBUG: Script is about to run __name__ check... ---")

if __name__ == "__main__":
    print("--- DEBUG: __name__ is '__main__', starting process. ---")
    preprocess_data()
else:
    print(f"--- DEBUG: __name__ is {__name__}, not running. ---")