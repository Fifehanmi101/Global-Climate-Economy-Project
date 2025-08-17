# ==========================================================
# src/data_loader.py
# ==========================================================
import os
import pandas as pd

DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')

def load_csv(filename):
    """
    Load a CSV file from the data folder and return a pandas DataFrame.
    """
    filepath = os.path.join(DATA_DIR, filename)
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return None
    
    try:
        df = pd.read_csv(filepath)
        return df
    except Exception as e:
        print(f"Failed to load {filename}: {e}")
        return None
