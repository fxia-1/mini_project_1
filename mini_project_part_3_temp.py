#part three but i can run it
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("penguins.csv")

print(df.info())

print(df['species'].nunique())
print(df['island'].nunique())

print(df.groupby('species')['body_mass_g'].mean())

print(df.groupby('island')['flipper_length_mm'].mean())

print(df.groupby('species')['bill_length_mm'].agg(['min', 'max', 'mean']))


print(df.groupby(['species', 'island'])['body_mass_g'].count())

print(df.groupby('species')['body_mass_g'].mean().idxmax())

print(df.groupby('island')['flipper_length_mm'].mean().sort_values(ascending=False))

group_counts = df.groupby(['species', 'island']).size()
print(group_counts[group_counts >= 20])


print(df.groupby('species')[['body_mass_g', 'flipper_length_mm']].mean())



print(df.groupby('island')['body_mass_g'].agg(['count', 'mean', 'std']))



penguin_regions = pd.DataFrame({
    'island': ['Biscoe', 'Dream', 'Torgersen'],
    'region': ['Antarctica', 'Antarctica', 'Antarctica']
})
df = pd.merge(df, penguin_regions, on='island', how='left')


print(df.groupby('region')['body_mass_g'].mean())


print(df['body_mass_g'].mean())
print(df.groupby('species')['body_mass_g'].mean())
#The species level averages are different from the overall average because the species-level only takes the masses from the specified species, which doesn't include all of the penguins.
#Groupby calculates the results within each species rather than the whole data set

df['species_lower'] = df['species'].str.lower()
print(df.head())

print(df.groupby('species_lower').size())


penguin_observations = pd.DataFrame({
    'island': ['Biscoe', 'Dream', 'Torgersen', 'Biscoe'], 
    'observation_date': ['2019-01-15', '2019-02-20', '2020-01-05', '2020-03-18']
})

print(penguin_observations)


penguin_observations['observation_date'] = pd.to_datetime(penguin_observations['observation_date'])
penguin_observations['year'] = penguin_observations['observation_date'].dt.year
print(penguin_observations)

df_merged = pd.merge(df, penguin_observations, on='island', how='left')
print(df_merged.head())