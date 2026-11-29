import pandas as pd
s=pd.read_csv("students_clean.csv"); e=pd.read_csv("enrollments.csv").dropna(subset=["marks"]); c=pd.read_csv("courses.csv")
m=e.merge(s,on="roll_no").merge(c,on="course_code")
a=m.groupby(["section","roll_no","name"])["marks"].mean().reset_index(name="average_mark")
best=a.loc[a.groupby("section")["average_mark"].idxmax(),["section","name","average_mark"]]
print(best.shape,best)
m["above_average"]=m["marks"]>m.groupby("course_code")["marks"].transform("mean")
r=m.groupby("course_code")["above_average"].mean().to_frame("proportion")
print(r.shape,r)
