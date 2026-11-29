# Name: Sarim Raza Ansari
# Roll number: 25K-0064
# Question 6 - UCI Dermatology dataset
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer, load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, precision_score, recall_score, f1_score

from sklearn.impute import SimpleImputer
from sklearn.metrics import ConfusionMatrixDisplay
# Source: https://archive.ics.uci.edu/ml/machine-learning-databases/dermatology/dermatology.data
columns = [
    "erythema", "scaling", "definite_borders", "itching",
    "koebner_phenomenon", "polygonal_papules", "follicular_papules",
    "oral_mucosal_involvement", "knee_elbow_involvement",
    "scalp_involvement", "family_history", "melanin_incontinence",
    "eosinophils_infiltrate", "PNL_infiltrate",
    "fibrosis_papillary_dermis", "exocytosis", "acanthosis",
    "hyperkeratosis", "parakeratosis", "clubbing_rete_ridges",
    "elongation_rete_ridges", "thinning_suprapapillary_epidermis",
    "spongiform_pustule", "munro_microabcess", "focal_hypergranulosis",
    "disappearance_granular_layer", "vacuolisation_basal_layer",
    "spongiosis", "saw_tooth_appearance_retes", "follicular_horn_plug",
    "perifollicular_parakeratosis", "inflammatory_mononuclear_infiltrate",
    "band_like_infiltrate", "age", "class"
]
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/dermatology/dermatology.data"
df = pd.read_csv(url, header=None, names=columns, na_values="?")
print("Missing values by column:\\n", df.isna().sum()[df.isna().sum() > 0])
# The age column contains missing values. Median imputation is reasonable for
# this numeric feature; the class label is never imputed.
df = df.dropna(subset=["class"])
X, y = df.drop(columns="class"), df["class"].astype(int)
X = pd.DataFrame(SimpleImputer(strategy="median").fit_transform(X), columns=X.columns)
Xtr, Xte, ytr, yte = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y)
scaler = StandardScaler().fit(Xtr)
model = KNeighborsClassifier(n_neighbors=5).fit(
    scaler.transform(Xtr), ytr)
pred = model.predict(scaler.transform(Xte))
print("Accuracy:", accuracy_score(yte, pred))
print(classification_report(yte, pred))
ConfusionMatrixDisplay.from_predictions(yte, pred, cmap="Blues")
plt.title("Dermatology - Scaled KNN")
plt.tight_layout(); plt.savefig("Q6_dermatology_confusion.png", dpi=150); plt.show()
# Inspect the off-diagonal cells to identify disease classes confused by KNN.
