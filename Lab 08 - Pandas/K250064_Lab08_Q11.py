import os
import pandas as pd
df=pd.read_csv("kaggle_dataset.csv")
print(df.shape,df.columns.tolist(),df.dtypes,df.isna().sum(),sep="\n")
df=df.drop_duplicates().copy()
for c in df.select_dtypes(include="number"): df[c]=df[c].fillna(df[c].median())
for c in df.select_dtypes(include="object"):
    if df[c].isna().any(): df[c]=df[c].fillna("Unknown")
print("Cleaned:",df.shape,df.isna().sum())
cats=df.select_dtypes(include=["object","category"]).columns.tolist()
nums=df.select_dtypes(include="number").columns.tolist()
if cats and nums: print(df.groupby(cats[0])[nums[0]].agg(["count","mean","min","max"]).sort_values("mean",ascending=False))
if len(cats)>1 and nums: print(df.pivot_table(index=cats[0],columns=cats[1],values=nums[0],aggfunc="mean"))
if cats: print(df.groupby(cats[0]).size().sort_values(ascending=False))
if os.path.getsize("kaggle_dataset.csv")<10*1024*1024: df.to_csv("kaggle_dataset_clean.csv",index=False)
