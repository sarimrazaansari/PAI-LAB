import pandas as pd
df=pd.read_csv("students.csv")
print(df.shape, df.dtypes, df.head(), df.tail(), df.isna().sum(), sep="\n")
print(df["section"].value_counts(dropna=False))
print(df["city"].value_counts(dropna=False))
