# 01_imports.py — Libraries & Global Settings

# Core libraries
import pandas as pd
import numpy as np

# Visualization
import matplotlib.pyplot as plt
import seaborn as sns

# Text / fuzzy matching (for city name cleaning)
from fuzzywuzzy import process

# Display options
pd.set_option("display.max_columns", 100)
pd.set_option("display.width", 120)

sns.set(style="whitegrid")

# For reproducibility
RANDOM_STATE = 42
np.random.seed(RANDOM_STATE)

print("Libraries imported successfully.")
