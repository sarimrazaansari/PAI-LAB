import pandas as pd
e=pd.read_csv("enrollments.csv").dropna(subset=["marks"])
c=pd.read_csv("courses.csv")
m=e.merge(c,on="course_code")
r=m.groupby("department").agg(enrolments=("course_code","size"),average_mark=("marks","mean"),distinct_students=("roll_no","nunique")).round(2)
print(r.shape,r)
print("Highest:",r["average_mark"].idxmax(),"Lowest:",r["average_mark"].idxmin())
