import pandas as pd
from url_feature_extractor import extract_features


# Load the cleaned URL dataset
df = pd.read_csv("scanner/dataset/url_dataset_cleaned.csv")

print("Original dataset loaded:", len(df))


# Extract features from every URL
features = df["url"].apply(extract_features)

# Convert extracted features into a DataFrame
features_df = pd.DataFrame(features.tolist())

# Keep the original labels
features_df["label"] = df["label"]


# Save the prepared dataset
features_df.to_csv(
    "scanner/dataset/url_features.csv",
    index=False
)

print("\nFeature extraction completed!")
print("Total URLs:", len(features_df))
print("Total features:", len(features_df.columns) - 1)
print("Saved as: scanner/dataset/url_features.csv")

from sklearn.model_selection import GroupShuffleSplit

# Load original dataset to obtain domain groups
original_df = pd.read_csv("scanner/dataset/url_dataset_cleaned.csv")

# Separate features and labels
X = features_df.drop(columns=["label"])
y = features_df["label"]

# Group URLs by domain to prevent domain leakage
groups = original_df["dom"]

# Split into 80% training and 20% testing
splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=0.20,
    random_state=42
)

train_index, test_index = next(
    splitter.split(X, y, groups)
)

X_train = X.iloc[train_index]
X_test = X.iloc[test_index]

y_train = y.iloc[train_index]
y_test = y.iloc[test_index]

print("\nTraining and testing split completed!")
print("Training URLs:", len(X_train))
print("Testing URLs:", len(X_test))

print("\nTraining label distribution:")
print(y_train.value_counts())

print("\nTesting label distribution:")
print(y_test.value_counts())

print(
    "\nShared domains:",
    len(set(groups.iloc[train_index]) & set(groups.iloc[test_index]))
)


from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# Create the Random Forest model
rf_model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced",
    n_jobs=-1
)

# Train the model
print("\nTraining Random Forest...")
rf_model.fit(X_train, y_train)

# Predict using testing data
y_pred = rf_model.predict(X_test)

# Evaluate the model
print("\n--- Random Forest Results ---")

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred))
print("Recall:", recall_score(y_test, y_pred))
print("F1 Score:", f1_score(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))


from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

# Create Logistic Regression pipeline
lr_model = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(
        max_iter=1000,
        class_weight="balanced",
        random_state=42
    ))
])

# Train the model
print("\nTraining Logistic Regression...")
lr_model.fit(X_train, y_train)

# Make predictions
lr_pred = lr_model.predict(X_test)

# Evaluate the model
print("\n--- Logistic Regression Results ---")

print("Accuracy:", accuracy_score(y_test, lr_pred))
print("Precision:", precision_score(y_test, lr_pred))
print("Recall:", recall_score(y_test, lr_pred))
print("F1 Score:", f1_score(y_test, lr_pred))

# Calculate false-positive rate
tn, fp, fn, tp = confusion_matrix(
    y_test, lr_pred
).ravel()

fpr = fp / (fp + tn)

print("False Positive Rate:", fpr)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, lr_pred))


from sklearn.ensemble import GradientBoostingClassifier

# Create Gradient Boosting model
gb_model = GradientBoostingClassifier(
    n_estimators=100,
    learning_rate=0.1,
    max_depth=3,
    random_state=42
)

# Train the model
print("\nTraining Gradient Boosting...")
gb_model.fit(X_train, y_train)

# Make predictions
gb_pred = gb_model.predict(X_test)

# Evaluate the model
print("\n--- Gradient Boosting Results ---")

print("Accuracy:", accuracy_score(y_test, gb_pred))
print("Precision:", precision_score(y_test, gb_pred))
print("Recall:", recall_score(y_test, gb_pred))
print("F1 Score:", f1_score(y_test, gb_pred))

tn, fp, fn, tp = confusion_matrix(
    y_test, gb_pred
).ravel()

print("False Positive Rate:", fp / (fp + tn))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, gb_pred))


import joblib
import os

# Create models folder if it doesn't exist
os.makedirs("scanner/models", exist_ok=True)

# Save the trained Random Forest model
joblib.dump(rf_model, "scanner/models/random_forest_url_model.pkl")

print("\nRandom Forest model saved successfully!")