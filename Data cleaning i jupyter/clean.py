import pandas as pd
df = pd.read_csv('customer_shopping_behavior.csv')
print(df.head())
print(df.info()) # gives all info of the data
print(df.describe()) #summary statistics of numerical columns
print(df.describe(include="all"))  #summary statistics for all columns numeric and non numeric
