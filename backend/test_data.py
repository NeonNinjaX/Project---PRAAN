import pandas as pd
import os

print("--- Script starting... ---")

# We are running this script from the 'backend' folder.
# The 'data' folder is also inside the 'backend' folder.
# So, the path is simple: 'data/training_setA'

# Get the current working directory (just for our information)
current_folder = os.getcwd()
print(f"I am currently in this folder: {current_folder}")

# This is the path we will try to find
DATA_PATH = os.path.join("data", "training_setA", "training_setA")
patient_file = "p000001.psv"
file_path = os.path.join(DATA_PATH, patient_file)

print(f"I am now trying to load this file: {file_path}")

# Load the file
try:
    df = pd.read_csv(file_path, sep='|')

    print("\n--- SUCCESS! File loaded. ---")

    # Show the first 10 rows
    print("\n--- First 10 Rows (Head) ---")
    print(df.head(10))

    # Show the last 10 rows
    print("\n--- Last 10 Rows (Tail) ---")
    print(df.tail(10))

    # Show a summary of all columns
    print("\n--- Data Summary (Info) ---")
    df.info()

    # Check the SepsisLabel column
    print("\n--- Sepsis Label Info ---")
    print(df['SepsisLabel'].value_counts())

except FileNotFoundError:
    print("\n--- !!! ERROR !!! ---")
    print(f"File not found at the path: {os.path.abspath(file_path)}")
    print("Please check your folder structure. I was looking for 'training_setA' inside a 'data' folder.")
    print("Your folder structure should be: backend -> data -> training_setA")

except Exception as e:
    print(f"An unexpected error occurred: {e}")