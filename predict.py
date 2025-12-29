import pandas as pd
import joblib
import numpy as np

# ================= LOAD MODEL & ENCODERS =================
print("Loading model and encoders...")

model = joblib.load("cyber_risk_model.pkl")
label_encoders = joblib.load("label_encoders.pkl")

# ================= CATEGORY RISK SCORING =================
def identity_risk(row):
    score = 0
    if row["MFA_Adoption"] == "None":
        score += 40
    elif row["MFA_Adoption"] == "Partial":
        score += 20

    if row["Password_Policy"] == "Weak":
        score += 40
    elif row["Password_Policy"] == "Medium":
        score += 20

    if row["Admin_Separate_Acc"] == "No":
        score += 20

    return min(score, 100)


def infrastructure_risk(row):
    score = 0
    if row["cloud_usage"] == "Full":
        score += 25
    if row["Remote_WorkRatio"] == "Full":
        score += 25
    if row["VPN_Usage"] == "No":
        score += 30

    return min(score, 100)


def human_risk(row):
    score = 0
    if row["Employee_Training"] == "None":
        score += 40
    elif row["Employee_Training"] == "Annual":
        score += 20

    if row["Phising_Awareness"] == "Low":
        score += 40
    elif row["Phising_Awareness"] == "Mid":
        score += 20

    if row["BYOD_Policy"] == "Yes":
        score += 20

    return min(score, 100)


def data_protection_risk(row):
    score = 0
    if row["Encryption_at_Rest"] == "No":
        score += 40

    if row["Backup_Frequency"] == "None":
        score += 40
    elif row["Backup_Frequency"] == "Monthly":
        score += 20

    if row["Incident_Response_Plan"] == "No":
        score += 20

    return min(score, 100)


def overall_risk(identity, infra, human, data):
    return int(
        0.30 * identity +
        0.25 * infra +
        0.20 * human +
        0.25 * data
    )

# ================= MAIN PREDICTION FUNCTION =================
def predict_risk(input_data):

    df = pd.DataFrame([input_data])
    df = df.astype(str)

    # -------- Compute category risks --------
    df["Identity_Risk"] = df.apply(identity_risk, axis=1)
    df["Infrastructure_Risk"] = df.apply(infrastructure_risk, axis=1)
    df["Human_Risk"] = df.apply(human_risk, axis=1)
    df["Data_Protection_Risk"] = df.apply(data_protection_risk, axis=1)

    df["Risk_Probability"] = df.apply(
        lambda x: overall_risk(
            x["Identity_Risk"],
            x["Infrastructure_Risk"],
            x["Human_Risk"],
            x["Data_Protection_Risk"]
        ),
        axis=1
    )
    df["Risk_Score"] = df["Risk_Probability"]

    # -------- Rename column to match training --------
    if "Industries" in df.columns:
        df.rename(columns={"Industries": "Industry"}, inplace=True)

    # -------- Keep ONLY columns used during training --------
    feature_columns = model.feature_names_in_
    df = df.reindex(columns=feature_columns, fill_value=0)

    # -------- Apply saved encoders safely --------
    for col, encoder in label_encoders.items():
        if col in df.columns and df[col].dtype == object:
            # Replace unseen labels with a placeholder
            df[col] = df[col].apply(lambda x: x if x in encoder.classes_ else "Other")
            # Extend encoder.classes_ if necessary
            if "Other" not in encoder.classes_:
                encoder.classes_ = np.append(encoder.classes_, "Other")
            df[col] = encoder.transform(df[col])

    # -------- ML Prediction --------
    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col])
        except:
            pass

    ml_risk = model.predict(df)[0]

    # -------- Output --------
    return {
        "Risk_Level": ml_risk,
        "Risk_Probability (%)": int(df["Risk_Probability"].values[0]),
        "Category_Risk_Breakdown": {
            "Identity": int(df["Identity_Risk"].values[0]),
            "Infrastructure": int(df["Infrastructure_Risk"].values[0]),
            "Human": int(df["Human_Risk"].values[0]),
            "Data_Protection": int(df["Data_Protection_Risk"].values[0])
        }
    }
