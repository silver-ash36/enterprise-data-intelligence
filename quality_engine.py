import re
from config import AGE_MIN, AGE_MAX, EMAIL_REGEX
from config import WEIGHT_REMOVAL, WEIGHT_EMAIL, WEIGHT_AGE

def evaluate_quality(df, cleaning_report, detected_cols):

    total = len(df)

    email_error = 0
    age_error = 0

    if detected_cols["email"]:
        col = detected_cols["email"]
        invalid = ~df[col].astype(str).str.contains(EMAIL_REGEX, regex=True)
        email_error = round(invalid.sum() / total * 100, 2) if total > 0 else 0

    if detected_cols["age"]:
        col = detected_cols["age"]
        invalid = (df[col] < AGE_MIN) | (df[col] > AGE_MAX)
        age_error = round(invalid.sum() / total * 100, 2) if total > 0 else 0

    score = 100 - (
        cleaning_report["Percent_Removed"] * WEIGHT_REMOVAL +
        email_error * WEIGHT_EMAIL +
        age_error * WEIGHT_AGE
    )

    score = round(max(0, score), 2)

    if score >= 85:
        risk = "LOW"
    elif score >= 60:
        risk = "MEDIUM"
    else:
        risk = "HIGH"

    return {
        "Email_Error_%": email_error,
        "Age_Error_%": age_error,
        "Data_Quality_Score": score,
        "Risk_Level": risk
    }