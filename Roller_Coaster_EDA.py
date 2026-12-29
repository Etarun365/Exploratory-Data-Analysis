# -*- coding: utf-8 -*-
# Roller Coaster Exploratory Data Analysis
# Original tutorial by Rob Mulla (Apache-2.0); adapted for standalone Python/Spyder.
# https://www.kaggle.com/code/robikscube/introduction-to-exploratory-data-analysis
# https://youtu.be/xi0vhXFPegw
# Changes: local file resolution, console output, standalone plots, pandas option and title typo.
# See LICENSE.txt and README.md for source and setup.

# %% Step 0: Imports and Reading Data
import pandas as pd
import numpy as np
import matplotlib.pylab as plt
import seaborn as sns
plt.style.use('ggplot')
pd.set_option('display.max_columns', 200)

# %%
from pathlib import Path

data_path = Path(__file__).resolve().with_name("coaster_db.csv") if "__file__" in globals() else Path.cwd() / "coaster_db.csv"
df = pd.read_csv(data_path)

# %% Step 1: Data Understanding
print(df.shape)

# %%
print(df.head(5))

# %%
print(df.columns)

# %%
print(df.dtypes)

# %%
print(df.describe())

# %% Step 2: Data Preparation
# Example of dropping columns
# df.drop(['Opening date'], axis=1)

# %%
df = df[['coaster_name',
    # 'Length', 'Speed',
    'Location', 'Status',
    # 'Opening date',
    #   'Type',
    'Manufacturer',
#     'Height restriction', 'Model', 'Height',
#        'Inversions', 'Lift/launch system', 'Cost', 'Trains', 'Park section',
#        'Duration', 'Capacity', 'G-force', 'Designer', 'Max vertical angle',
#        'Drop', 'Soft opening date', 'Fast Lane available', 'Replaced',
#        'Track layout', 'Fastrack available', 'Soft opening date.1',
#        'Closing date',
#     'Opened', 
    # 'Replaced by', 'Website',
#        'Flash Pass Available', 'Must transfer from wheelchair', 'Theme',
#        'Single rider line available', 'Restraint Style',
#        'Flash Pass available', 'Acceleration', 'Restraints', 'Name',
       'year_introduced',
        'latitude', 'longitude',
    'Type_Main',
       'opening_date_clean',
    #'speed1', 'speed2', 'speed1_value', 'speed1_unit',
       'speed_mph', 
    #'height_value', 'height_unit',
    'height_ft',
       'Inversions_clean', 'Gforce_clean']].copy()

# %%
df['opening_date_clean'] = pd.to_datetime(df['opening_date_clean'])

# %%
# Rename our columns
df = df.rename(columns={'coaster_name':'Coaster_Name',
                   'year_introduced':'Year_Introduced',
                   'opening_date_clean':'Opening_Date',
                   'speed_mph':'Speed_mph',
                   'height_ft':'Height_ft',
                   'Inversions_clean':'Inversions',
                   'Gforce_clean':'Gforce'})

# %%
print(df.isna().sum())

# %%
print(df.loc[df.duplicated()])

# %%
# Check for duplicate coaster name
print(df.loc[df.duplicated(subset=['Coaster_Name'])].head(5))

# %%
# Checking an example duplicate
print(df.query('Coaster_Name == "Crystal Beach Cyclone"'))

# %%
print(df.columns)

# %%
df = df.loc[~df.duplicated(subset=['Coaster_Name','Location','Opening_Date'])] \
    .reset_index(drop=True).copy()

# %% Step 3: Feature Understanding
print(df['Year_Introduced'].value_counts())

# %%
ax = df['Year_Introduced'].value_counts() \
    .head(10) \
    .plot(kind='bar', title='Top 10 Years Coasters Introduced')
ax.set_xlabel('Year Introduced')
ax.set_ylabel('Count')
plt.show()

# %%
ax = df['Speed_mph'].plot(kind='hist',
                          bins=20,
                          title='Coaster Speed (mph)')
ax.set_xlabel('Speed (mph)')
plt.show()

# %%
ax = df['Speed_mph'].plot(kind='kde',
                          title='Coaster Speed (mph)')
ax.set_xlabel('Speed (mph)')
plt.show()

# %%
print(df['Type_Main'].value_counts())

# %% Step 4: Feature Relationships
df.plot(kind='scatter',
        x='Speed_mph',
        y='Height_ft',
        title='Coaster Speed vs. Height')
plt.show()

# %%
plt.figure()
ax = sns.scatterplot(x='Speed_mph',
                y='Height_ft',
                hue='Year_Introduced',
                data=df)
ax.set_title('Coaster Speed vs. Height')
plt.show()

# %%
sns.pairplot(df,
             vars=['Year_Introduced','Speed_mph',
                   'Height_ft','Inversions','Gforce'],
            hue='Type_Main')
plt.show()

# %%
df_corr = df[['Year_Introduced','Speed_mph',
    'Height_ft','Inversions','Gforce']].dropna().corr()
print(df_corr)

# %%
plt.figure()
sns.heatmap(df_corr, annot=True)
plt.show()

# %% Step 5: Ask a Question about the data
ax = df.query('Location != "Other"') \
    .groupby('Location')['Speed_mph'] \
    .agg(['mean','count']) \
    .query('count >= 10') \
    .sort_values('mean')['mean'] \
    .plot(kind='barh', figsize=(12, 5), title='Average Coaster Speed by Location')
ax.set_xlabel('Average Coaster Speed')
plt.show()

