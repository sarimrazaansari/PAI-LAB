import pandas as pd
df=pd.read_csv("enrollments.csv").dropna(subset=["marks"]).copy()
def grade(x):
    if x>=80:return "A"
    if x>=70:return "B"
    if x>=60:return "C"
    if x>=50:return "D"
    return "F"
df["grade"]=df["marks"].apply(grade)
df["points"]=df["grade"].map({"A":4.0,"B":3.0,"C":2.0,"D":1.0,"F":0.0})
print(df["grade"].value_counts().sort_index())
result=df.groupby("course_code")["points"].mean().to_frame("average_points")
print(result.shape,result)
