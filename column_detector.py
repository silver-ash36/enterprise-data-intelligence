def detect_columns(df):

    columns = {col.lower(): col for col in df.columns}

    detected = {
        "email": None,
        "age": None,
        "salary": None,
        "department": None
    }

    for col in columns:
        if "mail" in col:
            detected["email"] = columns[col]
        elif "age" in col:
            detected["age"] = columns[col]
        elif "salary" in col or "income" in col:
            detected["salary"] = columns[col]
        elif "department" in col or "dept" in col:
            detected["department"] = columns[col]

    return detected