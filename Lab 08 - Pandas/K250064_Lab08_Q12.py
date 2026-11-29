import pandas as pd
df=pd.read_csv("kaggle_dataset.csv")
def summarise(df,group_col,value_col):
    """Return count, mean, minimum and maximum per group, sorted by descending mean."""
    return df.groupby(group_col)[value_col].agg(["count","mean","min","max"]).sort_values("mean",ascending=False)
cats=df.select_dtypes(include=["object","category"]).columns.tolist()
nums=df.select_dtypes(include="number").columns.tolist()
if cats and nums:
    r1=summarise(df,cats[0],nums[0]); print(r1.shape,r1)
if len(cats)>1 and nums:
    r2=summarise(df,cats[1],nums[0]); print(r2.shape,r2)
