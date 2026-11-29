import pandas as pd
df=pd.read_csv("students.csv")
print(df.iloc[2])
print(df.iloc[5:10][["name","cgpa"]])
idx=df.set_index("roll_no")
print(idx.loc["22K-1049"] if "22K-1049" in idx.index else "22K-1049 is not present in students.csv")
print(df.iloc[-3:])
