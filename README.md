# Cholesterol Distribution Plotter

This repository contains a single-purpose Python script that reads NHANES demographic and laboratory data, filters for male respondents aged 40–60, and then produces both a CSV table and a PNG plot showing the weighted distribution of total cholesterol (LBXTC) values. An annotation highlights the 184 mg/dL mark on the chart per the reporting requirements.

## Repository Contents

- `python_parser.py` – Main script that loads the `.xpt` files, filters/aggregates the data, writes the CSV, and saves the plot.
- `DEMO_L.xpt`, `TCHOL_L.xpt` – NHANES demographic and total cholesterol laboratory data (2021–2023 cycle).
- `cholesterol_distribution_males_40_60_2021_2023.csv` – Generated output table containing cholesterol bins (50–400 mg/dL, step 5) and weighted population percentages.
- `cholesterol_distribution_plot.png` – Generated distribution chart with the arrow pointing to 184 mg/dL.
- `Pipfile`, `Pipfile.lock` – Dependency specification (Pandas, NumPy, Matplotlib).

## Requirements

- Python 3.10 (matches `Pipfile` declaration).
- Pipenv (recommended) or another environment management tool capable of installing the listed dependencies.

## Setup

```bash
pipenv install        # or: pip install -r requirements.txt (if you convert the Pipfile)
```

The script expects the NHANES `.xpt` files in the repository root. If you place the data elsewhere, update `TCHOL_XPT` and `DEMO_XPT` variables at the top of `python_parser.py`.

## Usage

```bash
pipenv run python python_parser.py
```

The script performs the following steps:

1. Read `DEMO_L.xpt` and `TCHOL_L.xpt`.
2. Merge on respondent ID (`SEQN`).
3. Filter for males (`RIAGENDR == 1`), age 40–60, and non-null LBXTC/WTPH2YR values.
4. Bin cholesterol values from 50 to 400 in 5 mg/dL increments (implemented as `[50,55), [55,60), …, [400,405)`); bins beyond 393 mg/dL currently contain zero weight because the underlying data tops out at 393 mg/dL.
5. Sum lab weights (`WTPH2YR`) per bin, convert them to population percentages, and reindex so that bins with no observations still appear (with `population_perc = 0`).
6. Write the CSV (`cholesterol_distribution_males_40_60_2021_2023.csv`).
7. Plot the distribution, annotate 184 mg/dL via linear interpolation, and save `cholesterol_distribution_plot.png`.

## Output Details

- **CSV columns**
  - `cholesterol_level`: left edge of the 5 mg/dL bin (e.g., 50 represents `[50,55)`, 400 represents `[400,405)`).
  - `population_perc`: weighted percentage of the target population in that bin.

- **Plot**
  - X-axis spans 50–400 mg/dL, matching the bins above.
  - Y-axis shows percentages.
  - An arrow highlights the interpolated percentage at 184 mg/dL.

## Plot Preview

![Cholesterol Distribution Plot](cholesterol_distribution_plot.png)

## Verification Notes

- The dataset currently has no respondents below 62 mg/dL or above 393 mg/dL after filtering, so the bins at 50, 55, 395, 400, etc., legitimately display zero percentages.
- To confirm bin membership or recalculate statistics interactively, you can adapt the filtering and grouping logic in a notebook or a short Pandas script using the same Pipenv environment.

## Troubleshooting

- **Module Import Errors:** Ensure you run the script via `pipenv run` (or activate the environment) so Pandas, NumPy, and Matplotlib are available.
- **Different Data Locations:** Update the `TCHOL_XPT` and `DEMO_XPT` paths in `python_parser.py` if the `.xpt` files are stored elsewhere.

## License / Data Use

This repository only orchestrates publicly available NHANES datasets. Consult the NHANES documentation for terms of use and citation requirements when distributing analyses based on these files.
