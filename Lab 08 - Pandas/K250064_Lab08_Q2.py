import pandas as pd
df=pd.read_csv("students.csv")
avg=df["cgpa"].mean()
result=df.loc[df.cgpa>avg,["name","cgpa"]]
print("Shape:",result.shape)
print(result)
print("Count:",len(result))
print("Percentage:",round(len(result)/len(df)*100,2))
