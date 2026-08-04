import pandas as pd
import joblib

from imblearn.over_sampling import SMOTE
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import LinearSVC

from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

import pandas as pd

df = pd.read_csv(
    r"C:\Users\Lenovo\OneDrive\Desktop\FRAUD_DETECTION\data\bank_fraud-selected-columns.csv",
    nrows=100000
)

print(df.head())
df = df.drop(columns=["fraud_type"])

df = df.drop(columns=[
    "transaction_id",
    "customer_id",
    "transaction_date",
    "transaction_time"
])

encoders = {}

for col in df.select_dtypes(include="object").columns:
    encoder = LabelEncoder()
    df[col] = encoder.fit_transform(df[col])
    encoders[col] = encoder

X = df.drop("is_fraud", axis=1)
y = df["is_fraud"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

smote = SMOTE(random_state=42)

X_train, y_train = smote.fit_resample(X_train, y_train)

print("Before SMOTE")
print(y.value_counts())

print("\nAfter SMOTE")
print(pd.Series(y_train).value_counts())

lr = LogisticRegression(
    max_iter=1000,
    class_weight="balanced"
)

lr.fit(X_train, y_train)

lr_pred = lr.predict(X_test)

print("\n" + "="*60)
print("LOGISTIC REGRESSION")
print("="*60)
print("Accuracy:", accuracy_score(y_test, lr_pred))
print(confusion_matrix(y_test, lr_pred))
print(classification_report(y_test, lr_pred))

dt = DecisionTreeClassifier(
    random_state=42,
    class_weight="balanced"
)

dt.fit(X_train, y_train)

dt_pred = dt.predict(X_test)

print("\n" + "="*60)
print("DECISION TREE")
print("="*60)
print("Accuracy:", accuracy_score(y_test, dt_pred))
print(confusion_matrix(y_test, dt_pred))
print(classification_report(y_test, dt_pred))

rf = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)

rf.fit(X_train, y_train)

rf_pred = rf.predict(X_test)

print("\n" + "="*60)
print("RANDOM FOREST")
print("="*60)
print("Accuracy:", accuracy_score(y_test, rf_pred))
print(confusion_matrix(y_test, rf_pred))
print(classification_report(y_test, rf_pred))

svm = LinearSVC(
    class_weight="balanced",
    random_state=42,
    max_iter=5000
)

svm.fit(X_train, y_train)

svm_pred = svm.predict(X_test)

print("\n" + "="*60)
print("SVM")
print("="*60)
print("Accuracy:", accuracy_score(y_test, svm_pred))
print(confusion_matrix(y_test, svm_pred))
print(classification_report(y_test, svm_pred))

accuracies = {
    "Logistic Regression": accuracy_score(y_test, lr_pred),
    "Decision Tree": accuracy_score(y_test, dt_pred),
    "Random Forest": accuracy_score(y_test, rf_pred),
    "SVM": accuracy_score(y_test, svm_pred)
}

print("\n" + "="*60)
print("MODEL ACCURACY COMPARISON")
print("="*60)

for model, accuracy in accuracies.items():
    print(f"{model:<25} : {accuracy:.4f}")

best_model_name = max(accuracies, key=accuracies.get)
best_accuracy = accuracies[best_model_name]

print("\nBest Model :", best_model_name)
print("Best Accuracy :", round(best_accuracy, 4))

if best_model_name == "Logistic Regression":
    best_model = lr

elif best_model_name == "Decision Tree":
    best_model = dt

elif best_model_name == "Random Forest":
    best_model = rf

else:
    best_model = svm

joblib.dump(best_model, "model/fraud_model.pkl")
joblib.dump(encoders, "model/label_encoders.pkl")

print("\nBest Model Saved Successfully!")
print("Label Encoders Saved Successfully!")

print(confusion_matrix(y_test, rf_pred))

from sklearn.metrics import ConfusionMatrixDisplay
import matplotlib.pyplot as plt

ConfusionMatrixDisplay.from_estimator(rf, X_test, y_test)
plt.savefig("confusion_matrix.png")