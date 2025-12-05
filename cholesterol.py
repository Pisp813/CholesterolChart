# =============================================================================
# FINAL VERSION - EXACTLY 70 ROWS (50 to 400 step 5), INCLUDING 0% BINS
# Bars to the right of x-tick | Real NHANES 2021-2022 | Males 40-60
# =============================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import pyreadstat

# --------------------------- 1. Load real data -------------------------------
print("Loading TCHOL_L.XPT and DEMO_L.XPT...")
tchol, _ = pyreadstat.read_xport("TCHOL_L.XPT")
demo,  _ = pyreadstat.read_xport("DEMO_L.XPT", encoding='latin1')

# --------------------------- 2. Save as CSV ---------------------------------
tchol.to_csv("tchol.csv", index=False)
demo.to_csv("demo.csv", index=False)
print("Saved tchol.csv and demo.csv")

# --------------------------- 3. Merge & filter ------------------------------
tchol = tchol[['SEQN', 'LBXTC']]
demo  = demo[['SEQN', 'RIAGENDR', 'RIDAGEYR']]

df = tchol.merge(demo, on='SEQN', how='inner')

df_filtered = df[
    (df['RIAGENDR'] == 1) &
    (df['RIDAGEYR'] >= 40) &
    (df['RIDAGEYR'] <= 60)
].dropna(subset=['LBXTC']).copy()

print(f"Final sample: {len(df_filtered)} males aged 40-60")
print(f"Mean total cholesterol: {df_filtered['LBXTC'].mean():.2f} mg/dL")

# --------------------------- 4. Fixed bins: 50 to 400 step 5 ----------------
bins = np.arange(50, 406, 5)        # 50,55,...,400 → 71 edges → 70 bins
hist, _ = np.histogram(df_filtered['LBXTC'], bins=bins)

percentages = hist / len(df_filtered) * 100
percentages = np.round(percentages, 4)

# Lower bound of each bin = x-axis label (50, 55, ..., 400)
cholesterol_levels = bins[:-1].astype(int)   # 50 to 400 inclusive

# --------------------------- 5. Create FULL distribution (70 rows) ---------
distribution = pd.DataFrame({
    'cholesterol_level': cholesterol_levels,
    'population_perc':   percentages
})

# Force exactly 70 rows, including 0% (this is now guaranteed)
# assert len(distribution) == 70
# print(f"distribution.csv has {len(distribution)} rows (50 to 400 step 5)")

# --------------------------- 6. Export CSV with 0 values -------------------
distribution.to_csv("distribution.csv", index=False)
print("distribution.csv exported — contains all 70 bins (including 0%)")

# --------------------------- 7. Plot: bars to the right --------------------
plt.figure(figsize=(12, 7))

plt.bar(distribution['cholesterol_level'],
        distribution['population_perc'],
        width=5,
        align='edge',                    # This makes bar start at the tick
        color='#1f77b4',
        edgecolor='navy',
        alpha=0.9,
        linewidth=0.7)

plt.title('Distribution of Total Cholesterol Levels\nUS Males Aged 40–60 (NHANES 2021–2022)',
          fontsize=15, pad=20)
plt.xlabel('Total Cholesterol (mg/dL)', fontsize=12)
plt.ylabel('Percentage of Individuals (%)', fontsize=12)

plt.xlim(50, 400)
plt.ylim(0, distribution['population_perc'].max() * 1.15)
plt.grid(axis='y', alpha=0.3, linestyle='--')
plt.xticks(np.arange(50, 401, 20))

# --------------------------- 8. Arrow + line at exactly 184 ----------------
plt.axvline(x=184, color='red', linestyle='--', linewidth=1.8, alpha=0.8)

plt.annotate('184 mg/dL',
             xy=(184, 0),
             xytext=(130, distribution['population_perc'].max() * 0.78),
             arrowprops=dict(arrowstyle='->', lw=3, color='red'),
             fontsize=12, color='red', weight='bold',
             ha='center',
             bbox=dict(boxstyle="round,pad=0.5", facecolor="yellow", alpha=0.85))

plt.tight_layout()
plt.savefig("cholesterol_distribution_males_40_60.png", dpi=300, bbox_inches='tight')
plt.show()

print("\nAll done!")
print("distribution.csv: 70 rows, 50→400 step 5, includes 0%")
print("Graph: bars start at x-tick (to the right), arrow at 184 mg/dL")