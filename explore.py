# Reflection 1: A boolean filter keeps rows that meet a condition and
# excludes rows that do not. For example, it can keep only South sales.
# Reflection 2: df['revenue'] returns a Series, while df[['revenue']]
# returns a DataFrame. This matters when an operation expects a table.
# Reflection 3: I would choose pandas because I can repeat the same
# analysis on updated datasets without manually repeating Excel steps.

import pandas as pd
from pathlib import Path

data = Path(__file__).resolve().parent / 'data'

# Exercise 1 - Load it
print('Exercise 1')
df = pd.read_csv(data / 'retail_sales.csv')
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2 - Filter by region
print('\nExercise 2')
south = df[df['region'] == 'South']
print(len(south))
print(south.head())

# Exercise 3 - Top 5 by revenue
print('\nExercise 3')
print(df.sort_values('revenue', ascending=False).head())

# Exercise 4 - Two-condition filter
print('\nExercise 4')
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print(len(big_south))
print(big_south.head())

# Exercise 5 - A new column
print('\nExercise 5')
df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print(df['per_unit'].mean())

# Exercise 6 - Unique values
print('\nExercise 6')
print(df['region'].unique())
print(df['region'].value_counts())

# Exercise 7 - Select columns
print('\nExercise 7')
selected = df[['region', 'product', 'revenue']]
print(selected.shape)

# Exercise 8 - Save
print('\nExercise 8')
output = data / 'explored.csv'
df.to_csv(output, index=False)
print('File exists:', output.exists())
with output.open(encoding='utf-8') as f:
    print(f.readline().strip())
