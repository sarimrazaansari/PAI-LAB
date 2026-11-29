# Name: Sarim Raza Ansari
# Roll number: 25K-0064
# Question 7 - Reusable evaluation function
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer, load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, precision_score, recall_score, f1_score

def evaluate(model, X_train, X_test, y_train, y_test):
    """Fit model and return test metrics plus a majority-class baseline accuracy."""
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    baseline_model = DummyClassifier(strategy="most_frequent").fit(
        X_train, y_train)
    return {
        "accuracy": accuracy_score(y_test, predictions),
        "macro_precision": precision_score(y_test, predictions, average="macro", zero_division=0),
        "macro_recall": recall_score(y_test, predictions, average="macro", zero_division=0),
        "macro_f1": f1_score(y_test, predictions, average="macro", zero_division=0),
        "baseline_accuracy": baseline_model.score(X_test, y_test)
    }

for name, loader in [("Iris", load_iris), ("Breast cancer", load_breast_cancer)]:
    ds = loader(as_frame=True)
    X, y = ds.data, ds.target
    Xtr, Xte, ytr, yte = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)
    scaler = StandardScaler().fit(Xtr)
    result = evaluate(KNeighborsClassifier(n_neighbors=5),
                      scaler.transform(Xtr), scaler.transform(Xte), ytr, yte)
    print(name, result)
