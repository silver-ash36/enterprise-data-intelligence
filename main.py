import sys
import os
import pandas as pd
from config import OUTPUT_FOLDER

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
base_path = os.path.dirname(__file__)
from column_detector import detect_columns
from cleaning_engine import clean_dataframe
from quality_engine import evaluate_quality
from recommendation_engine import generate_recommendations
from dashboard_builder import build_dashboard


def main():

    print("Enterprise Data Intelligence PRO Starting...")

    # ===============================
    # GET FILE NAME FROM USER
    # ===============================

    file_name = "Dirty_10k_Data.xlsx"
    base_path = os.path.dirname(__file__)
    input_file = os.path.join(base_path, file_name)
    if not os.path.exists(input_file):
        print("File not found!")
        return

    print("File detected:", input_file)

    # Read file
    if input_file.endswith(".csv"):
        df = pd.read_csv(input_file)
    else:
        df = pd.read_excel(input_file)

    # Detect important columns automatically
    detected_cols = detect_columns(df)

    # Clean data
    df_clean, cleaning_report = clean_dataframe(df)

    # Evaluate quality
    quality_metrics = evaluate_quality(df_clean, cleaning_report, detected_cols)

    # Generate recommendations
    recommendations = generate_recommendations(quality_metrics)

    # Ensure output folder exists
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    output_path = os.path.join(OUTPUT_FOLDER, "Enterprise_Report.xlsx")

    # Build executive dashboard
    build_dashboard(
        df_clean,
        cleaning_report,
        quality_metrics,
        recommendations,
        output_path
    )

    print("Report generated successfully.")
    print("Output saved at:", output_path)


if __name__ == "__main__":
    main()
