import pandas as pd
df=pd.read_csv("students.csv")
print("Before:",df.shape,df.isna().sum())
df=df.drop_duplicates().copy()
df["section"]=df["section"].str.strip().str.upper()
df["city"]=df["city"].fillna("Unknown")
df["cgpa"]=df["cgpa"].fillna(round(df["cgpa"].mean(),2))
print("After:",df.shape,df.isna().sum())
df.to_csv("students_clean.csv",index=False)
