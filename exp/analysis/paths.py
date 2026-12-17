from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABELS = {'E1':'M1', 'A3':'M2', 'R':'M3', 'M':'M4'}

def model_dir(key):
    if key in LABELS or key in LABELS.values():
        return ROOT/'models'/LABELS.get(key,key)
    return ROOT/'controls'/key
