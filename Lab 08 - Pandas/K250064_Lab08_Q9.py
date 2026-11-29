import pandas as pd
s=pd.read_csv("students.csv"); c=pd.read_csv("courses.csv"); e=pd.read_csv("enrollments.csv")
for name,d in [("students",s),("courses",c),("enrollments",e)]:
    print(name,d.shape,"missing",d.isna().sum().to_dict(),"duplicates",d.duplicated().sum())
print("Section spellings:",s["section"].unique().tolist())
print("Unknown roll numbers:")
print(e.loc[~e.roll_no.isin(s.roll_no),["roll_no","course_code"]])
print("Unknown course codes:")
print(e.loc[~e.course_code.isin(c.course_code),["roll_no","course_code"]])
