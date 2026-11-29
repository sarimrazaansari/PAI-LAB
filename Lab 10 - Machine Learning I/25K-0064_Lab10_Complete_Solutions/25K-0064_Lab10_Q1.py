# Name: Sarim Raza Ansari
# Roll number: 25K-0064
# Question 1 - Breast cancer workflow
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
print("Class counts:\n", y.value_counts())
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)
baseline = DummyClassifier(strategy="most_frequent").fit(X_train, y_train)
plain = KNeighborsClassifier(n_neighbors=5).fit(X_train, y_train)
plain_pred = plain.predict(X_test)
scaler = StandardScaler().fit(X_train)
X_train_s, X_test_s = scaler.transform(X_train), scaler.transform(X_test)
scaled = KNeighborsClassifier(n_neighbors=5).fit(X_train_s, y_train)
scaled_pred = scaled.predict(X_test_s)
print("Baseline accuracy:", baseline.score(X_test, y_test))
print("Unscaled KNN accuracy:", accuracy_score(y_test, plain_pred))
print("Scaled KNN accuracy:", accuracy_score(y_test, scaled_pred))
print("Unscaled confusion matrix (malignant, benign):\n",
      confusion_matrix(y_test, plain_pred, labels=["malignant", "benign"]))
print("Scaled confusion matrix (malignant, benign):\n",
      confusion_matrix(y_test, scaled_pred, labels=["malignant", "benign"]))
print("Mean area is measured in hundreds/thousands while mean smoothness is a small decimal.")
print("KNN distances are dominated by large-scale columns without standardisation; scaling gives each feature a comparable contribution.")
