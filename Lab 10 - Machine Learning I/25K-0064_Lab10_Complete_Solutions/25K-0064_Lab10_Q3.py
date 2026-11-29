# Name: Sarim Raza Ansari
# Roll number: 25K-0064
# Question 3 - Dummy strategies on both datasets
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer, load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, precision_score, recall_score, f1_score

datasets = {
    "Iris": (load_iris(as_frame=True).data,
             load_iris(as_frame=True).target),
    "Breast cancer": (load_breast_cancer(as_frame=True).data,
             load_breast_cancer(as_frame=True).target)
}
for name, (X, y) in datasets.items():
    Xtr, Xte, ytr, yte = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)
    print("\\n", name)
    for strategy in ["most_frequent", "stratified", "uniform"]:
        dummy = DummyClassifier(strategy=strategy, random_state=42).fit(Xtr, ytr)
        print(strategy, "accuracy:", round(dummy.score(Xte, yte), 4))
# most_frequent predicts the training majority class; stratified samples labels
# using the training class proportions; uniform chooses each class equally.
# On these imbalanced datasets, most_frequent is the simple accuracy baseline;
# stratified is a useful additional chance baseline that respects imbalance.
