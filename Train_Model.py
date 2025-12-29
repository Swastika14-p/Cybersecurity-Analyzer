import pandas as pd # Load the CSV data file
from sklearn.model_selection import train_test_split  #Splits Data into Training And Testing preventing Overfitting
from sklearn.preprocessing import LabelEncoder #Convert Text categories Into numbers...Ml models cannot understand Strings
from sklearn.ensemble import RandomForestClassifier # ML model uses  lot  decision trees to develop accuracy
from sklearn.metrics import accuracy_score, classification_report #Evaluates How good the model is
import joblib #Saves the trained model to disk

# ================= LOAD DATA =================
#df = pd.read_csv("cyber_risk_dataset.csv") # Reads dataset into memory
df = pd.read_csv(
    "cyber_risk_dataset.csv",
    keep_default_na=False
)

df = df.astype(str)


# ================= ENCODE CATEGORICAL DATA =================
label_encoders = {} #Dictionary to store Encoding Rules

for column in df.select_dtypes(include=['object']).columns: # Find all text based columns
    if column != "Risk_Level": # Excludes the target Variable...
        le = LabelEncoder()
        df[column] = le.fit_transform(df[column])
        label_encoders[column] = le #Stores encoders using consistent mapping

# ================= FEATURES & TARGET =================
X = df.drop(columns=["Risk_Level"])
y = df["Risk_Level"]  # This tells how input leads to risk levels...

# ================= TRAIN TEST SPLIT =================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)   # 80% for training and 20% for testing, stratify=y keeps the risk classes balanced

# ================= MODEL =================
model = RandomForestClassifier(
    n_estimators=150,
    max_depth=12,
    random_state=42
)     # 150 decision trees,depth limited to prevent overfitting

model.fit(X_train, y_train) # Model learns pattern

# ================= EVALUATION =================
y_pred = model.predict(X_test) # Predicts risk level for unseen organization

print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# ================= SAVE MODEL =================
joblib.dump(model, "cyber_risk_model.pkl")
joblib.dump(label_encoders, "label_encoders.pkl")

print("Model and encoders saved successfully!")
