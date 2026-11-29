# Name: Sarim Raza Ansari
# Roll number: 25K-0064
# Question 12 - Confusion matrix heatmaps
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer, load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, precision_score, recall_score, f1_score

import seaborn as sns
from sklearn.metrics import confusion_matrix
data = load_breast_cancer(as_frame=True)
X, y = data.data, data.target.map({0: "malignant", 1: "benign"})
Xtr, Xte, ytr, yte = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)
scaler = StandardScaler().fit(Xtr)
model = KNeighborsClassifier(n_neighbors=5).fit(scaler.transform(Xtr), ytr)
pred = model.predict(scaler.transform(Xte))
labels = ["malignant", "benign"]
cm_counts = confusion_matrix(yte, pred, labels=labels)
cm_normalised = confusion_matrix(yte, pred, labels=labels, normalize="true")
fig, axes = plt.subplots(1, 2, figsize=(11, 4))
sns.heatmap(cm_counts, annot=True, fmt="d", cmap="Blues",
            xticklabels=labels, yticklabels=labels, ax=axes[0])
axes[0].set_title("Confusion Matrix - Counts")
axes[0].set_xlabel("Predicted"); axes[0].set_ylabel("Actual")
sns.heatmap(cm_normalised * 100, annot=True, fmt=".1f", cmap="Blues",
            xticklabels=labels, yticklabels=labels, ax=axes[1], vmin=0, vmax=100)
axes[1].set_title("Confusion Matrix - Row Percentages")
axes[1].set_xlabel("Predicted"); axes[1].set_ylabel("Actual")
plt.tight_layout(); plt.savefig("Q12_confusion_heatmaps.png", dpi=150); plt.show()
# Row normalisation shows the percentage of each actual class assigned to
# each prediction, making class-wise error rates comparable despite unequal
# class sizes; raw counts do not show those proportions directly.
