#part one
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("penguins.csv")



print("First few rows:")
print(df.head())

print("Info:")
print(df.info())


print("Descriptive statistics:")
print(df.describe())





#I just dropped all of the rows with missing data because there are only 10 rows out of >340 that contain missing data, making them statistically insignificant.
df_new = df.dropna(subset=['bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g', 'sex']).copy()






#I am using a histogram to view the flipper lengths of all of the penguins because it is easy to analyze the distribution of flipper lengths and to see which lengths are most common
plt.hist(df_new['flipper_length_mm'])

plt.title("Flipper lengths of Penguins")
plt.xlabel("Flipper length (mm)")
plt.ylabel("Number of Penguins (penguins)")
plt.show()


#I am using a scatter plot to graph the size of the bill length versus the bill depth, because it will be simple to find a correlation between the bill length and bill depth.
plt.scatter(df_new['bill_length_mm'], df_new['bill_depth_mm'])

plt.title("Bill length vs. bill depth of Penguins")
plt.xlabel("Bill length (mm)")
plt.ylabel("Bill depth (mm)")
plt.show()



#I am using a box plot to graph the distribution of the body masses, because it is easy to see the median, quartiles, and range of the masses.
plt.boxplot(df_new['body_mass_g'])

plt.title("Distribution of body masses within Penguins")
plt.ylabel("Body mass (grams)")

plt.show()




"""
The most common flipper length among the penguins was around 190mm, with a second peak around 210mm.
There was no correlation between bill length and bill depth, as the scatter plot had a random-looking distribution.
The median body mass of the penguins was around 4.06 kilograms, with a maximum of 6.3kg and a minimum of 2.7kg.
"""