import pandas as pd
df=pd.read_csv("enrollments.csv").dropna(subset=["marks"])
report=df.groupby("roll_no").agg(courses=("course_code","nunique"),total_marks=("marks","sum"),average_marks=("marks","mean"),best_mark=("marks","max"),worst_mark=("marks","min"),average_attendance=("attendance","mean")).round(2)
print(report.shape)
print(report.sort_values("average_marks",ascending=False).head(10))
report.to_csv("student_course_report.csv")
