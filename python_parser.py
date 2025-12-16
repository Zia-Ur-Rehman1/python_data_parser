import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


TCHOL_XPT = "./TCHOL_L.xpt"
DEMO_XPT = "./DEMO_L.xpt"

demo = pd.read_sas(DEMO_XPT, format="xport")
tchol = pd.read_sas(TCHOL_XPT, format="xport")

df = demo.merge(tchol, on="SEQN", how="inner")

df = df[
    (df["RIAGENDR"] == 1) &
    (df["RIDAGEYR"] >= 40) &
    (df["RIDAGEYR"] <= 60) &
    (df["LBXTC"].notna()) &
    (df["WTPH2YR"].notna())
]

bins = np.arange(50, 410, 5)
df["chol_bin"] = pd.cut(df["LBXTC"], bins=bins, right=False)


interval_index = pd.IntervalIndex.from_breaks(bins, closed="left")
dist = (
    df.groupby("chol_bin", observed=True)["WTPH2YR"]
    .sum()
    .reindex(interval_index, fill_value=0)
    .rename_axis("chol_bin")
    .reset_index()
)

total_weight = dist["WTPH2YR"].sum()
dist["population_perc"] = dist["WTPH2YR"] / total_weight * 100

dist["cholesterol_level"] = dist["chol_bin"].apply(
    lambda x: int(x.left)
)

final_df = dist[
    ["cholesterol_level", "population_perc"]
].sort_values("cholesterol_level")

final_df.to_csv(
    "cholesterol_distribution_males_40_60_2021_2023.csv",
    index=False
)

print("CSV saved: cholesterol_distribution_males_40_60_2021_2023.csv")

plt.figure()
plt.plot(
    final_df["cholesterol_level"],
    final_df["population_perc"]
)
plt.xlabel("Total Cholesterol (mg/dL)")
plt.ylabel("Percentage of Individuals (%)")
plt.xlim(50, 400)

x_vals = final_df["cholesterol_level"].values
y_vals = final_df["population_perc"].values
y_184 = np.interp(184, x_vals, y_vals)

plt.annotate(
    "184 mg/dL",
    xy=(184, y_184),
    xytext=(240, y_184 + max(y_vals) * 0.2),
    arrowprops=dict(arrowstyle="->")
)

plt.tight_layout()
plt.savefig(
    "cholesterol_distribution_plot.png",
    dpi=300,
    bbox_inches="tight"
)
print("Plot saved: cholesterol_distribution_plot.png")
