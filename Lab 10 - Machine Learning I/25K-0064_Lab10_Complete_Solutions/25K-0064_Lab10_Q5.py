# Name: Sarim Raza Ansari
# Roll number: 25K-0064
# Question 5 - KNN metrics and voting weights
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
Xtr, Xte, ytr, yte = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)
scaler = StandardScaler().fit(Xtr)
Xtr_s, Xte_s = scaler.transform(Xtr), scaler.transform(Xte)
rows = []
for metric in ["euclidean", "manhattan"]:
    for weights in ["uniform", "distance"]:
        model = KNeighborsClassifier(n_neighbors=5, metric=metric,
                                     weights=weights).fit(Xtr_s, ytr)
        pred = model.predict(Xte_s)
        rows.append({"metric": metric, "weights": weights,
                     "accuracy": accuracy_score(yte, pred),
                     "malignant_recall": recall_score(
                         yte, pred, pos_label="malignant")})
print(pd.DataFrame(rows).to_string(index=False))
# uniform gives every neighbour one vote. distance weights nearer neighbours
# more heavily (typically inverse distance), so a close point can outweigh
# several more distant neighbours.
