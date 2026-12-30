"""
Training Script — TA 12 / Modul 14 XGBoost
Studi Kasus: Prediksi Risiko Tsunami Global (Kaggle)
Nama: Sigit Miraj Permana | NIM: 301240037
Seed: 301240037
"""
import json, joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix
from sklearn.tree import DecisionTreeClassifier

try:
    from xgboost import XGBClassifier
    USE_XGB = True
except ImportError:
    from sklearn.ensemble import GradientBoostingClassifier
    USE_XGB = False

SEED = 301240037
np.random.seed(SEED)

df = pd.read_csv('data/earthquake_data_tsunami.csv')
alert_map = {'green': 0, 'yellow': 1, 'orange': 2, 'red': 3}
df['alert_encoded'] = df['alert'].map(alert_map)

feature_cols = ['magnitude', 'depth', 'sig', 'mmi', 'cdi', 'nst', 'dmin', 'gap', 'latitude', 'longitude', 'alert_encoded', 'Year', 'Month']
X = df[feature_cols]
y = df['tsunami']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=SEED, stratify=y)
scale_pos_weight = round(int((y_train == 0).sum()) / int((y_train == 1).sum()), 3)

if USE_XGB:
    model = XGBClassifier(
        n_estimators=160,
        max_depth=4,
        learning_rate=0.06,
        subsample=0.85,
        colsample_bytree=0.85,
        reg_alpha=0.1,
        reg_lambda=1.5,
        scale_pos_weight=scale_pos_weight,
        random_state=SEED,
        eval_metric='logloss'
    )
    model.fit(X_train, y_train)
else:
    sw = np.where(y_train == 1, scale_pos_weight, 1.0)
    model = GradientBoostingClassifier(n_estimators=160, max_depth=4, learning_rate=0.06, subsample=0.85, random_state=SEED)
    model.fit(X_train, y_train, sample_weight=sw)

y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]

print("Accuracy :", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred))
print("Recall   :", recall_score(y_test, y_pred))
print("F1-Score :", f1_score(y_test, y_pred))
print("ROC-AUC  :", roc_auc_score(y_test, y_prob))
print("CM       :\n", confusion_matrix(y_test, y_pred))
joblib.dump({'model': model, 'feature_cols': feature_cols, 'alert_map': alert_map, 'scale_pos_weight': scale_pos_weight}, 'model/xgboost_tsunami_model.pkl')
