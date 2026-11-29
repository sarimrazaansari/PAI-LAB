# Name: Sarim Raza Ansari
# Roll number: 25K-0064
# Question 10 - KNN decision regions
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
X = iris.data[["petal length (cm)", "petal width (cm)"]]
y = iris.target
Xtr, Xte, ytr, yte = train_test_split(
    X, y, test_size=0.2, random_state=3, stratify=y)
x_min, x_max = Xtr.iloc[:, 0].min() - .5, Xtr.iloc[:, 0].max() + .5
y_min, y_max = Xtr.iloc[:, 1].min() - .5, Xtr.iloc[:, 1].max() + .5
xx, yy = np.meshgrid(np.arange(x_min, x_max, .02),
                     np.arange(y_min, y_max, .02))
grid = np.c_[xx.ravel(), yy.ravel()]
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
for ax, k in zip(axes, [1, 15, 60]):
    model = KNeighborsClassifier(n_neighbors=k).fit(Xtr, ytr)
    regions = model.predict(grid).reshape(xx.shape)
    ax.contourf(xx, yy, regions, alpha=.3, cmap="viridis")
    for label, name in enumerate(iris.target_names):
        part = Xtr[ytr == label]
        ax.scatter(part.iloc[:, 0], part.iloc[:, 1], label=name, s=16)
    ax.set_title(f"k = {k}")
    ax.set_xlabel("Petal length (cm)"); ax.set_ylabel("Petal width (cm)")
axes[0].legend()
plt.tight_layout(); plt.savefig("Q10_decision_regions.png", dpi=150); plt.show()
# As k increases, the boundary becomes smoother and less sensitive to individual
# training points; very large k can let the majority class dominate.
