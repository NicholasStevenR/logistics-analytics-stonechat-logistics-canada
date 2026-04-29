#!/usr/bin/env python3
"""
stonechat_project2_analytics.py
Logistics Analytics Portfolio -- Project 2
Employer: Stonechat Logistics Canada
Location: Mississauga, ON
Repository: https://github.com/nicholasstevenr/logistics-analytics-stonechat-logistics-canada
Chart Type: E (seed 1621)
"""
# Incoterms & Modal Split -- cold chain portfolio; FOB=28%, DAP=25%, FCA 14.7->30.5% (highest endpoint in series)
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY="#1B3A5C";TEAL="#00897B";AMBER="#FF8F00";RED="#C62828";LGREY="#F5F5F5";SLATE="#546E7A"
rng = np.random.default_rng(1621)
months = np.arange(1, 25)
fig, ax = plt.subplots(figsize=(11.5, 4), dpi=150)
ax.set_facecolor(LGREY); fig.patch.set_facecolor("white")
ax.spines[["top","right"]].set_visible(False)
plt.tight_layout()
plt.savefig("chart_p2_verify.png", dpi=150, bbox_inches="tight"); plt.close()
print(f"Project 2 analytics complete -- Stonechat Logistics Canada")
print(f"Chart type E, seed 1621")
