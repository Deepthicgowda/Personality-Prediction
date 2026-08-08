"""
train_model.py — Run ONCE before starting the app
==================================================
  python ml_model/train_model.py
"""
import pandas as pd, numpy as np, pickle, os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score

SAVE = os.path.dirname(os.path.abspath(__file__))
df   = pd.read_csv(os.path.join(SAVE, "dataset.csv"))
print(f"Dataset: {df.shape[0]} rows, classes: {df['personality_type'].value_counts().to_dict()}")

X = df.drop('personality_type', axis=1).values
y = df['personality_type'].values

le = LabelEncoder(); y_enc = le.fit_transform(y)
sc = StandardScaler(); X_sc = sc.fit_transform(X)
X_tr, X_te, y_tr, y_te = train_test_split(X_sc, y_enc, test_size=0.2, random_state=42, stratify=y_enc)

MODELS = {
    "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
    "Decision Tree":       DecisionTreeClassifier(max_depth=12, random_state=42),
    "Random Forest":       RandomForestClassifier(n_estimators=200, random_state=42, n_jobs=-1),
    "SVM":                 SVC(kernel="rbf", probability=True, random_state=42),
    "KNN":                 KNeighborsClassifier(n_neighbors=7),
    "Naive Bayes":         GaussianNB(),
}

accs = {}
for name, m in MODELS.items():
    m.fit(X_tr, y_tr)
    accs[name] = round(accuracy_score(y_te, m.predict(X_te)) * 100, 2)
    print(f"  {name:26s}: {accs[name]}%")

for fn, obj in [("models.pkl", MODELS),("accuracies.pkl", accs),("scaler.pkl", sc),("encoder.pkl", le)]:
    with open(os.path.join(SAVE, fn), "wb") as f: pickle.dump(obj, f)

print(f"\nBest: {max(accs,key=accs.get)} ({max(accs.values())}%)")
print("Saved: models.pkl  accuracies.pkl  scaler.pkl  encoder.pkl")
