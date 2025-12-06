import os
import json
from typing import Optional, List, Dict
import sys

# Get the project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

_patient_data = None
_food_drug_data = None

def get_project_root():
    """Get the absolute path to the project root."""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.dirname(current_dir)  # Go up one level from Frontend

def load_patient_data():
    """Load patient data from JSON file."""
    global _patient_data
    if _patient_data is None:
        try:
            # Try multiple possible locations
            possible_paths = [
                os.path.join(get_project_root(), '100_patients_final_updated.json'),
                os.path.join(BASE_DIR, '100_patients_final_updated.json'),
                os.path.join(BASE_DIR, 'Data', '100_patients_final_updated.json'),
                '100_patients_final_updated.json'
            ]
            
            for path in possible_paths:
                if os.path.exists(path):
                    with open(path, 'r', encoding='utf-8') as f:
                        _patient_data = json.load(f)
                    print(f"Loaded patient data from: {path}")
                    break
            else:
                print("Patient data file not found. Creating empty dataset.")
                _patient_data = []
                
        except Exception as e:
            print(f"Error loading patient data: {e}")
            _patient_data = []
    return _patient_data

def find_patient_by_name(name: str) -> Optional[dict]:
    """Find patient by name (case-insensitive, partial match)."""
    if not name:
        return None
    data = load_patient_data()
    name_lower = name.strip().lower()
    
    # Exact match first
    for p in data:
        try:
            if 'Name' in p and p['Name'] and p['Name'].strip().lower() == name_lower:
                return p
        except Exception:
            continue
    
    # Partial match
    for p in data:
        try:
            if 'Name' in p and p['Name'] and name_lower in p['Name'].strip().lower():
                return p
        except Exception:
            continue
    
    # First word match
    first_name = name_lower.split()[0] if ' ' in name_lower else name_lower
    for p in data:
        try:
            if 'Name' in p and p['Name']:
                patient_name_lower = p['Name'].strip().lower()
                if first_name in patient_name_lower:
                    return p
        except Exception:
            continue
    
    return None

def load_food_drug_dataset():
    """Load food-drug interaction dataset."""
    global _food_drug_data
    if _food_drug_data is None:
        try:
            # Try multiple possible locations
            possible_paths = [
                os.path.join(get_project_root(), 'Drug to Food interactions Dataset.json'),
                os.path.join(BASE_DIR, 'Drug to Food interactions Dataset.json'),
                os.path.join(BASE_DIR, 'Data', 'Drug to Food interactions Dataset.json'),
                'Drug to Food interactions Dataset.json'
            ]
            
            for path in possible_paths:
                if os.path.exists(path):
                    with open(path, 'r', encoding='utf-8') as f:
                        _food_drug_data = json.load(f)
                    print(f"Loaded food-drug data from: {path}")
                    break
            else:
                print("Food-drug data file not found. Creating empty dataset.")
                _food_drug_data = []
                
        except Exception as e:
            print(f"Error loading food-drug data: {e}")
            _food_drug_data = []
    return _food_drug_data

def find_food_drug_interaction(drug_name: str, food_name: str) -> List[Dict]:
    """Find food-drug interactions by drug and food names."""
    data = load_food_drug_dataset()
    if not data:
        return []
    
    drug_lower = (drug_name or '').strip().lower()
    food_lower = (food_name or '').strip().lower()
    
    results = []
    
    for item in data:
        try:
            # Check if drug name matches
            item_name = str(item.get('name', '')).lower()
            item_ref = str(item.get('reference', '')).lower()
            
            # Match if drug is in name or food is in reference
            drug_match = drug_lower in item_name if drug_lower else False
            food_match = food_lower in item_ref if food_lower else False
            
            if drug_match or food_match:
                results.append(item)
                
        except Exception:
            continue
    
    return results[:10]  # Return at most 10 results