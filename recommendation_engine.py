def generate_recommendations(metrics):

    rec = []

    if metrics["Risk_Level"] == "HIGH":
        rec.append("Immediate data governance intervention required.")

    if metrics["Email_Error_%"] > 5:
        rec.append("Improve email validation at input level.")

    if metrics["Age_Error_%"] > 5:
        rec.append("Apply age validation rules in system forms.")

    if not rec:
        rec.append("Data quality is acceptable. Maintain current controls.")

    return rec