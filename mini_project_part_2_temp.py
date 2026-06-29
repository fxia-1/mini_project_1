#part two but i can run it
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("penguins.csv")


print(df.tail(5))


print(df.shape)
print(df.columns)

print(df.info())
#Yes, there are missing values

print(df.describe())

print(df[['species', 'island', 'body_mass_g']])

print(df[df['island'] == 'Biscoe'])

print(df[df['body_mass_g'] > 5000])


print(df.sort_values(by='bill_length_mm', ascending=False))
#Yes, penguins with longer bills tend to appear heavier

print(df['species'].value_counts())
#Adelie penguins are the most common species

print(df['island'].unique())

print(df['sex'].nunique())
#There are 3 because at line 338 in the penguins.csv file the gender is a '.' for some reason, but it isn't a missing value so ig it counts

df[df['flipper_length_mm'] == df['flipper_length_mm'].max()]



print("Index ", df['body_mass_g'].idxmin(), ", Species ", df.loc[df['body_mass_g'].idxmin(), 'species'])

df.nsmallest(5, 'flipper_length_mm')

df[df['flipper_length_mm'].between(180, 210)]

print(df.duplicated().any())

df['sex'] = df['sex'].str.lower()


df['species_code'] = df['species'].map({'Adelie': 1, 'Chinstrap': 2, 'Gentoo': 3})
df.head()

df['bill_ratio'] = df['bill_length_mm'] / df['bill_depth_mm']
df.head()

df.select_dtypes(include=[np.number]).corr()
#Flipper length is most strongly correlated with body mass

print(df.isnull().sum())

print(df[df['body_mass_g'].isnull() & df['species'].notnull()])

df = df.dropna(thresh=5)
df

df['sex'] = df['sex'].fillna("Unknown")

df.loc[df['body_mass_g'].isnull(), 'body_mass_g'] = df['body_mass_g'].mean()

