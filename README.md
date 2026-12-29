# Roller Coaster Exploratory Data Analysis

Complete local version of Rob Mulla's video tutorial, "Exploratory Data Analysis with Pandas Python."

## Contents
- `Roller_Coaster_EDA.ipynb` — the six tutorial steps, executed with verified output tables and figures.
- `Roller_Coaster_EDA.py` — equivalent Python script, divided into Spyder cells.
- `coaster_db.csv` — original Kaggle dataset (1,087 rows, 56 columns).
- `charts/` — eight PNG charts generated from the actual data.
- `coaster_cleaned.csv` — cleaned output from Step 2.
- `location_average_speed.csv` — answer to Step 5, including record counts.
- `requirements.txt` — libraries needed to run the project.
- `LICENSE.txt` — Apache License 2.0 for the adapted notebook and script.

## Run in Spyder (Anaconda)
1. Extract the ZIP to a folder on your computer.
2. In Spyder, open `Roller_Coaster_EDA.py` in the extracted folder.
3. If needed, install the required packages from Anaconda Prompt: `pip install -r requirements.txt` (run this command from the extracted project folder).
4. Press F5 (Run file) to run the entire analysis. Use Ctrl+Enter to run individual cells in order.
5. Read the Console for tables and the Plots pane for graphs. The script resolves the CSV relative to its own file when run as a file. When running cells individually, set Spyder's working directory to the extracted project folder.

## Run in Jupyter Notebook
1. Open a terminal or Anaconda Prompt in the extracted project folder.
2. Install dependencies if required: `pip install -r requirements.txt`.
3. If Jupyter is not installed: `pip install notebook`.
4. Run `jupyter notebook`, then open `Roller_Coaster_EDA.ipynb` and select **Restart Kernel and Run All Cells**.
5. The notebook already contains actual executed outputs from this build.

## Analysis steps (matching the tutorial)
0. Import libraries and read the CSV.
1. Understand shape, sample rows, column names, data types and descriptive statistics.
2. Keep relevant columns, convert dates, rename columns, examine missing values and duplicates, and remove duplicates on name/location/opening date.
3. Explore introductions by year, speed histogram and KDE, and coaster type counts.
4. Compare speed and height (including year-based color), create the pairplot and correlation heatmap.
5. Compare average speed by location using at least 10 available speed values and excluding Other.

## Results from the included dataset
- Raw data: 1,087 rows × 56 columns.
- Cleaned data: 990 rows × 13 columns (97 duplicate records removed using the tutorial's composite key).
- Most frequent year introduced: 1999 (46 records).
- Mean recorded speed: 49.02 mph.
- Highest eligible average-speed location: Busch Gardens Williamsburg, 58.32 mph (11 reported speeds).
- The correlation matrix uses 67 complete records across all five numeric fields; missing values are not imputed. These results describe the source dataset, not all roller coasters.

## Attribution and changes
Tutorial: Rob Mulla, [YouTube](https://youtu.be/xi0vhXFPegw).
Original notebook: [Introduction to Exploratory Data Analysis](https://www.kaggle.com/code/robikscube/introduction-to-exploratory-data-analysis), version 2, released under the Apache License 2.0.
Dataset: Rob Mulla, [Roller Coaster Database](https://www.kaggle.com/datasets/robikscube/rollercoaster-database), licensed CC0: Public Domain per Kaggle metadata. The included CSV was obtained from that original Kaggle dataset. SHA-256: ab5252b3a4d8e8fa523b41f8e05b0e08fdce3d73bdb49220e9d94364202ac240.

The project adapts the original notebook rather than claiming its work as independent authorship. Changes are limited to the local CSV path, explicit pandas display setting, spelling/title fixes, documentation/attribution, executed outputs, and a Spyder-friendly script. The CSV and analysis logic are unchanged. Cleaned data, ranking table and chart PNGs are added as convenient output exports.
