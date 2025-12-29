import random
import pandas as pd

#ORGANIZATION PROFILE
Industries =["Retail","Finance","Healthcare","Education","Technology","Logistics"]
Company_Size =["Small","Medium"]
Revenue_Tier =["Low","Mid","High"]
Tech_dependency=["Low","Mid","High"]

#INFRASTRUCTURE AND ACCESS
cloud_usage =["None","Partial","Full"]
Remote_WorkRatio =["None","Partial","Full"]
VPN_Usage =["Yes","No"]
Admin_Separate_Acc =["Yes","No"]

#IDENTITY AND DATA SECURITY
MFA_Adoption =["None","Partial","Full"]
Password_Policy =["Weak","Medium","Strong"]
Backup_Frequency =["None","Monthly","Weekly","Daily"]
Encryption_at_Rest =["Yes","No"]

#HUMAN FACTOR
Employee_Training = ["None","Annual","Regular"]
Phising_Awareness =["Low","Mid","High"]
BYOD_Policy =["Yes","No"]

#INCIDENT HISTORY
Previous_Breach =["Yes","No"]
Incident_Response_Plan =["Yes","No"]

# ================= CATEGORY SCORING =================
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

# ================= OVERALL RISK =================
def overall_risk(row):
    return int(
        0.30 * row["Identity_Risk"] +
        0.25 * row["Infrastructure_Risk"] +
        0.20 * row["Human_Risk"] +
        0.25 * row["Data_Protection_Risk"]
    )
# ================= DATASET GENERATION =================
data = []

for _ in range(1200):
    row = {
        "Industry": random.choice(Industries),
        "Company_Size": random.choice(Company_Size),
        "Revenue_Tier": random.choice(Revenue_Tier),
        "Tech_dependency": random.choice(Tech_dependency),

        "cloud_usage": random.choice(cloud_usage),
        "Remote_WorkRatio": random.choice(Remote_WorkRatio),
        "VPN_Usage": random.choice(VPN_Usage),
        "Admin_Separate_Acc": random.choice(Admin_Separate_Acc),

        "MFA_Adoption": random.choice(MFA_Adoption),
        "Password_Policy": random.choice(Password_Policy),
        "Backup_Frequency": random.choice(Backup_Frequency),
        "Encryption_at_Rest": random.choice(Encryption_at_Rest),

        "Employee_Training": random.choice(Employee_Training),
        "Phising_Awareness": random.choice(Phising_Awareness),
        "BYOD_Policy": random.choice(BYOD_Policy),

        "Previous_Breach": random.choice(Previous_Breach),
        "Incident_Response_Plan": random.choice(Incident_Response_Plan)
    }

    # Category risks
    row["Identity_Risk"] = identity_risk(row)
    row["Infrastructure_Risk"] = infrastructure_risk(row)
    row["Human_Risk"] = human_risk(row)
    row["Data_Protection_Risk"] = data_protection_risk(row)

    # Overall risk
    row["Risk_Score"] = overall_risk(row)

    # Risk level
    if row["Risk_Score"] <= 25:
        row["Risk_Level"] = "Low"
    elif row["Risk_Score"] <= 50:
        row["Risk_Level"] = "Medium"
    elif row["Risk_Score"] <= 75:
        row["Risk_Level"] = "High"
    else:
        row["Risk_Level"] = "Critical"

    row["Risk_Probability"] = row["Risk_Score"]

    data.append(row)
    df=pd.DataFrame(data)
    df.to_csv("Cyber_Risk_Dataset.csv", index=False)
    print("Dataset with category-wise risk scoring created successfully!")