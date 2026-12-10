import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# 2. Build the exact path to your dataset
DATA_PATH = BASE_DIR / "data" / "sleep_health_lifestyle.csv"

df = pd.read_csv(DATA_PATH)

class LinearRegressionModel():
    def __init__(self):
        pass