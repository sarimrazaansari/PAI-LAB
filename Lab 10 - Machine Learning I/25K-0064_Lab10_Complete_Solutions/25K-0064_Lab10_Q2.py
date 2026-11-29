# Name: Sarim Raza Ansari
# Roll number: 25K-0064
# Question 2 - Metrics by hand for both classes
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer, load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, precision_score, recall_score, f1_score

data = load_breast_cancer(as_frame=True)
X, y = data.data, data.target.map({0: "malignant", 1: "benign"})
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25,
    random_state=42, stratify=y)
scaler = StandardScaler().fit(Xtr)
model = KNeighborsClassifier(n_neighbors=5).fit(scaler.transform(Xtr), ytr)
pred = model.predict(scaler.transform(Xte))
labels = ["malignant", "benign"]
cm = confusion_matrix(yte, pred, labels=labels)
print("Confusion matrix:\n", cm)
for i, label in enumerate(labels):
    tp = cm[i, i]
    fp = cm[:, i].sum() - tp
    fn = cm[i, :].sum() - tp
    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0
    print(f"{label}: TP={tp}, FP={fp}, FN={fn}")
    print(f"  precision={precision:.4f}, recall={recall:.4f}, F1={f1:.4f}")
print(classification_report(yte, pred, labels=labels, digits=4))
# Malignant recall is especially important: a false negative means a malignant
# tumour is predicted benign, which may delay further medical investigation.
