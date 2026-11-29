# Name: Sarim Raza Ansari
# Roll number: 25K-0064
# Question 4 - Effect of test-set size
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
test_sizes = np.round(np.arange(0.10, 0.501, 0.05), 2)
means, stds = [], []
for size in test_sizes:
    scores = []
    for seed in range(10):
        Xtr, Xte, ytr, yte = train_test_split(
            X, y, test_size=float(size), random_state=seed, stratify=y)
        scaler = StandardScaler().fit(Xtr)
        model = KNeighborsClassifier(n_neighbors=5).fit(
            scaler.transform(Xtr), ytr)
        scores.append(model.score(scaler.transform(Xte), yte))
    means.append(np.mean(scores)); stds.append(np.std(scores))
    print(f"test_size={size:.2f}: mean={means[-1]:.4f}, std={stds[-1]:.4f}")
plt.errorbar(test_sizes, means, yerr=stds, marker="o", capsize=4)
plt.xlabel("test_size"); plt.ylabel("Mean test accuracy")
plt.title("Breast Cancer KNN: Test Size vs Accuracy (10 seeds)")
plt.grid(alpha=0.25); plt.tight_layout()
plt.savefig("Q4_test_size_error_bars.png", dpi=150); plt.show()
# A larger test set estimates generalisation more reliably but leaves fewer
# training examples; a smaller test set leaves more training data but gives
# a noisier estimate. Error bars show variation across the ten seeds.
