import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Run from project root: python src/performance_analytics.py
BASE = Path(__file__).resolve().parents[1]
RAW = BASE / "data" / "raw"
OUT = BASE / "outputs"
OUT.mkdir(exist_ok=True)

fund_master = pd.read_csv(RAW / "01_fund_master.csv")
nav = pd.read_csv(RAW / "02_nav_history.csv")
bench = pd.read_csv(RAW / "10_benchmark_indices.csv")

# The complete computed outputs are already included in outputs/.
# This script is a simplified runner template. Open notebooks/Performance_Analytics.ipynb
# for the complete step-by-step workflow.
print("Input rows:")
print("fund_master", fund_master.shape)
print("nav_history", nav.shape)
print("benchmark_indices", bench.shape)
print("Outputs are available in:", OUT)
