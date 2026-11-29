# Name: Sarim Raza Ansari
# Roll number: 25K-0064
# Question 9 - Prediction probabilities for ten test flowers
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer, load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, precision_score, recall_score, f1_score

iris = load_iris(as_frame=True)
X, y = iris.data, iris.target
Xtr, Xte, ytr, yte = train_test_split(
    X, y, test_size=0.2, random_state=3, stratify=y)
model = KNeighborsClassifier(n_neighbors=5).fit(Xtr, ytr)
probabilities = model.predict_proba(Xte)
pred = model.predict(Xte)
for i in range(min(10, len(Xte))):
    print("index:", Xte.index[i], "prediction:", iris.target_names[pred[i]],
          "probabilities:", dict(zip(iris.target_names, probabilities[i].round(3))))
confidence = probabilities.max(axis=1)
least_i = int(np.argmin(confidence))
least_index = Xte.index[least_i]
print("Least sure flower:", least_index,
      "prediction:", iris.target_names[pred[least_i]],
      "probabilities:", probabilities[least_i])
train_plot = Xtr.copy()
train_plot["species"] = ytr.map(dict(enumerate(iris.target_names)))
plt.figure(figsize=(8, 6))
for species in iris.target_names:
    part = train_plot[train_plot.species == species]
    plt.scatter(part["petal length (cm)"], part["petal width (cm)"], label=species, alpha=.65)
flower = Xte.iloc[least_i]
plt.scatter(flower["petal length (cm)"], flower["petal width (cm)"],
            marker="*", s=350, edgecolors="black", label="Least certain test flower")
plt.xlabel("Petal length (cm)"); plt.ylabel("Petal width (cm)")
plt.legend(); plt.title("Least Certain Iris Test Flower")
plt.tight_layout(); plt.savefig("Q9_least_certain_flower.png", dpi=150); plt.show()
