import pandas as pd
s=pd.read_csv("students_clean.csv")
e=pd.read_csv("enrollments.csv").dropna(subset=["marks"])
c=pd.read_csv("courses.csv")
m=e.merge(s,on="roll_no").merge(c,on="course_code")
a=m.pivot_table(index="city",columns="department",values="marks",aggfunc="mean").round(2)
n=m.pivot_table(index="city",columns="department",values="marks",aggfunc="count",fill_value=0)
print("Average marks",a.shape,a)
print("Enrolment counts",n.shape,n)
