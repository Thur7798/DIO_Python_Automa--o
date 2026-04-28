import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.metrics import roc_curve, roc_auc_score
from sklearn.metrics import precision_recall_curve
from imblearn.over_sampling import SMOTE
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from xgboost import XGBClassifier
import matplotlib.pyplot as plt


url = "https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv"

df = pd.read_csv(url)

#print(df["Class"].value_counts(normalize=True))

df["Amount_log"] = np.log1p(df["Amount"])

scaler = StandardScaler()

df["Amount_scaled"] = scaler.fit_transform(df[["Amount"]])

x = df.drop("Class", axis=1)
y = df["Class"]

x_train, x_test, y_train, y_test = train_test_split(
    x, y, stratify=y, test_size=0.3, random_state=42
)

model = LogisticRegression(max_iter=1000)

model.fit(x_train, y_train)

y_pred = model.predict(x_test)

#print(classification_report(y_test, y_pred))

y_probs = model.predict_proba(x_test)[:,1]

# fpr, tpr, _ = roc_curve(y_test, y_probs)

# plt.plot(fpr, tpr)
# plt.title("ROC curve")
# plt.xlabel("False positive Rate")
# plt.ylabel("True positive rate")
# #plt.show()

# print("AUC: ", roc_auc_score(y_test, y_probs))


# precision, recall, _ = precision_recall_curve(y_test, y_probs)

# plt.plot(recall, precision)
# plt.title("Precision-Recall Curve")
# plt.xlabel("Recall")
# plt.ylabel("Precision")
# plt.show()


#Undersampling
fraudes = df[df["Class"]==1]
normais = df[df["Class"]==0]

df_under = pd.concat([fraudes, normais])

#Oversampling

smote = SMOTE()

x_res, y_res = smote.fit_resample(x, y) 

rf = RandomForestClassifier(
    n_estimators=50,
    max_depth=10,
    class_weight="balanced",
    n_jobs=1,
    random_state=42
)

rf.fit(x_train, y_train)

y_pred_rf = rf.predict(x_test)

#print(classification_report(y_test, y_pred_rf))

pipeline = Pipeline([

    ("scaler", StandardScaler()),
    ("model", LogisticRegression(max_iter=1000))
])

pipeline.fit(x_train)

y_pred = pipeline.predict(x_test)

threshold = 0.3

y_pred_custom = (y_probs > threshold).astype(int)

#print(classification_report(y_test, y_pred_custom))

xgb = XGBClassifier(
    scale_pos_weight = 10,
    use_label_encoder = False,
    eval_metric = "logloss"
)

xgb.fit(x_train, y_train)

y_pred_xgb = xgb.predict(x_test)

print(classification_report(y_test, y_pred_xgb))

