# --- Setup & Data Loading ---
import matplotlib.pyplot as plt
import pandas as pd

print("script started")
# Load World Bank health expenditure dataset using a raw string for the Windows path
df = pd.read_csv(r"C:\Users\ADMIN\Downloads\WB_HNP_SH_XPD_CHEX_GD_ZS.csv")

# --- Initial Inspection ---
df.info()  # Schema, column types, and non-null counts
print(df.isnull().sum())  # Baseline missing-value count per column

# --- Cleaning ---
# Drop rows without an observation value so averages and rankings aren't skewed
df_clean = df.dropna(subset=['OBS_VALUE'])
print(df_clean.shape)  # Confirm remaining row/column counts after filtering

# --- Exploratory Summary ---
print(df_clean['OBS_VALUE'].describe())  # Spread, quartiles, min, and max
# Verify which indicator(s) are present
print(df_clean['INDICATOR_LABEL'].unique())
print(df_clean['TIME_PERIOD'].min())  # Earliest year in the cleaned data
print(df_clean['TIME_PERIOD'].unique())  # All years covered

# --- Aggregations ---
# Yearly mean trend across all areas
print(df_clean.groupby('TIME_PERIOD')['OBS_VALUE'].mean())

# Rank all reference areas from highest to lowest average value
print(
    df_clean.groupby('REF_AREA_LABEL')['OBS_VALUE']
    .mean()
    .sort_values(ascending=False)
)

# Isolate the top 10 areas for reporting and plotting
top_ten = (
    df_clean.groupby('REF_AREA_LABEL')['OBS_VALUE']
    .mean()
    .nlargest(10)
)
print(top_ten)

# --- Visualization ---
top_ten.plot(kind='bar')
plt.show()
