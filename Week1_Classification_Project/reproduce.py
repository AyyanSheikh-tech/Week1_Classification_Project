"""Rebuild the headline results from the raw data. Run: python reproduce.py"""
from math import sqrt
from pathlib import Path
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, confusion_matrix, precision_score,
                             recall_score, roc_auc_score)
from sklearn.model_selection import (StratifiedKFold, cross_val_predict,
                                     cross_val_score, train_test_split)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, RobustScaler

raw = pd.read_csv(Path(__file__).parent / "data" / "shop_orders.csv")

# 1. Cleaning (same rules as Day 2)
df = raw.drop_duplicates().copy()
df["product"] = df["product"].str.strip().str.title().fillna("Unknown")
df["city"] = df["city"].str.strip().str.title().replace({"Lahor": "Lahore"}).fillna("Unknown")
df = df.dropna(subset=["quantity", "unit_price_pkr"])
df = df[(df.quantity > 0) & (df.quantity % 1 == 0) & (df.unit_price_pkr > 0)]
df = df.drop_duplicates().reset_index(drop=True)

# 2. Target and features
df["large_order"] = (df.quantity >= 3).astype(int)
dates = pd.to_datetime(df.order_date, format="%Y-%m-%d", errors="coerce")
df["is_weekend"] = dates.dt.dayofweek.map(lambda d: "Unknown" if pd.isna(d) else ("Yes" if d >= 5 else "No"))
df["week_of_month"] = dates.dt.day.map(lambda d: "Unknown" if pd.isna(d) else f"Week {int((d - 1) // 7 + 1)}")
cat = ["product", "city", "is_weekend", "week_of_month"]
X, y = df[cat + ["unit_price_pkr"]], df.large_order
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

def make(clf):
    return Pipeline([("prep", ColumnTransformer([
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat),
        ("num", RobustScaler(), ["unit_price_pkr"])])), ("clf", clf)])

# 3. Models
base = DummyClassifier(strategy="most_frequent").fit(X_tr, y_tr)
logreg = make(LogisticRegression(C=1.0, max_iter=1000)).fit(X_tr, y_tr)
balanced = make(LogisticRegression(C=1.0, max_iter=1000, class_weight="balanced")).fit(X_tr, y_tr)

print(f"Raw rows {len(raw)} | clean rows {len(df)} | removed {len(raw) - len(df)}")
print(f"Target: small {(y == 0).sum()}, large {(y == 1).sum()} | train {len(y_tr)} | test {len(y_te)}")
for name, m in [("Baseline", base), ("Logistic regression", logreg), ("Balanced logistic", balanced)]:
    p = m.predict(X_te)
    tn, fp, fn, tp = confusion_matrix(y_te, p).ravel()
    print(f"{name:20} acc {accuracy_score(y_te, p):.2%} | large precision "
          f"{precision_score(y_te, p, zero_division=0):.2%} | large recall {recall_score(y_te, p):.2%} "
          f"| TN {tn} FP {fp} FN {fn} TP {tp}")

pred = logreg.predict(X_te)
acc, n = accuracy_score(y_te, pred), len(y_te)
z = 1.96
mid = (acc + z*z/(2*n)) / (1 + z*z/n)
half = z * sqrt(acc*(1-acc)/n + z*z/(4*n*n)) / (1 + z*z/n)
print(f"95% interval for test accuracy (Wilson): {mid-half:.0%} to {mid+half:.0%}")

# 4. Training-only checks
cv = StratifiedKFold(5, shuffle=True, random_state=42)
m = make(LogisticRegression(C=1.0, max_iter=1000))
print(f"Train CV accuracy: model {cross_val_score(m, X_tr, y_tr, cv=cv).mean():.2%}, "
      f"baseline {cross_val_score(base, X_tr, y_tr, cv=cv).mean():.2%}")
oof = cross_val_predict(m, X_tr, y_tr, cv=cv, method="predict_proba")[:, 1]
print(f"Train out-of-fold ROC AUC: {roc_auc_score(y_tr, oof):.2f}")

# 5. Accuracy trap and error groups
keep = y_te[y_te == 0].index.append(y_te[y_te == 1].sample(3, random_state=42).index)
s = pd.Series(pred, index=y_te.index)
print(f"Imbalanced subset: n {len(keep)}, large {y_te[keep].mean():.2%}, "
      f"accuracy {accuracy_score(y_te[keep], s[keep]):.2%}, recall {recall_score(y_te[keep], s[keep]):.2%}")
prob = pd.Series(logreg.predict_proba(X_te)[:, 1], index=y_te.index)
miss = prob[(y_te == 1) & (s == 0)]
print(f"Missed large orders {len(miss)}: below 0.20 = {(miss < 0.2).sum()}, "
      f"0.20-0.40 = {((miss >= 0.2) & (miss < 0.4)).sum()}, 0.40-0.50 = {(miss >= 0.4).sum()}")

assert (len(df), len(y_tr), len(y_te)) == (192, 153, 39)
assert confusion_matrix(y_te, pred).tolist() == [[28, 0], [11, 0]]
assert confusion_matrix(y_te, balanced.predict(X_te)).tolist() == [[19, 9], [9, 2]]
print("All headline numbers reproduced.")
