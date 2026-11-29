# Name: Sarim Raza Ansari
# Roll number: 25K-0064
# Question 8 - Enrolment passed prediction (requires cleaned Lab 08 data)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer, load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, precision_score, recall_score, f1_score

DATA_FILE = "Lab08_cleaned.csv"
PASSED_COLUMN = "passed"
df = pd.read_csv(DATA_FILE)
required = ["attendance", "cgpa", PASSED_COLUMN]
missing = [c for c in required if c not in df.columns]
if missing:
    raise ValueError(f"Missing required columns: {missing}. Check the Lab 08 file/column names.")
df = df[required].dropna()
X, y = df[["attendance", "cgpa"]], df[PASSED_COLUMN]
Xtr, Xte, ytr, yte = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)
scaler = StandardScaler().fit(Xtr)
model = KNeighborsClassifier(n_neighbors=5).fit(scaler.transform(Xtr), ytr)
pred = model.predict(scaler.transform(Xte))
baseline = DummyClassifier(strategy="most_frequent").fit(Xtr, ytr)
print("Baseline:", baseline.score(Xte, yte))
print("Scaled KNN:", accuracy_score(yte, pred))
print(classification_report(yte, pred, zero_division=0))
