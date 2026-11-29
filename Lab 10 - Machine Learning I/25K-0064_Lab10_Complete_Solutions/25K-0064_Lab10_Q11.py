# Name: Sarim Raza Ansari
# Roll number: 25K-0064
# Question 11 - Kaggle / categorical classification dataset
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer, load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, precision_score, recall_score, f1_score

DATA_FILE = "kaggle_classification.csv"
LABEL = "label"
df = pd.read_csv(DATA_FILE)
if LABEL not in df.columns:
    raise ValueError(f"Set LABEL to the categorical target column. Columns: {list(df.columns)}")
df = df.dropna(subset=[LABEL]).copy()
y = df.pop(LABEL)
if len(df) < 200:
    raise ValueError("Dataset must contain at least 200 labelled rows.")
if y.nunique() < 2:
    raise ValueError("Target must contain at least two classes.")
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics import ConfusionMatrixDisplay
numeric = df.select_dtypes(include=np.number).columns.tolist()
categorical = [c for c in df.columns if c not in numeric]
preprocess = ColumnTransformer([
    ("num", Pipeline([("imputer", SimpleImputer(strategy="median")),
                      ("scale", StandardScaler())]), numeric),
    ("cat", Pipeline([("imputer", SimpleImputer(strategy="most_frequent")),
                      ("onehot", OneHotEncoder(handle_unknown="ignore"))]), categorical)
])
Xtr, Xte, ytr, yte = train_test_split(
    df, y, test_size=0.2, random_state=42, stratify=y)
from sklearn.pipeline import make_pipeline
model = make_pipeline(preprocess, KNeighborsClassifier(n_neighbors=5))
baseline = DummyClassifier(strategy="most_frequent").fit(Xtr, ytr)
model.fit(Xtr, ytr)
pred = model.predict(Xte)
print("Baseline:", baseline.score(Xte, yte))
print("Scaled KNN accuracy:", accuracy_score(yte, pred))
print("Confusion matrix:\\n", confusion_matrix(yte, pred))
print(classification_report(yte, pred, zero_division=0))
ConfusionMatrixDisplay.from_predictions(yte, pred, cmap="Blues")
plt.tight_layout(); plt.savefig("Q11_kaggle_confusion.png", dpi=150); plt.show()
