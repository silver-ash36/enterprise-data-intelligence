import os
import pandas as pd
from openpyxl.chart import BarChart, PieChart, Reference
from openpyxl.styles import Font, Alignment
from openpyxl.utils import get_column_letter


def build_dashboard(
    df_clean,
    cleaning_report,
    quality_metrics,
    recommendations,
    output_path
):

    # Ensure output folder exists
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:

        # ==================================================
        # 1️⃣ Clean Data Sheet
        # ==================================================
        df_clean.to_excel(writer, sheet_name="Clean_Data", index=False)
        ws_clean = writer.sheets["Clean_Data"]
        ws_clean.auto_filter.ref = ws_clean.dimensions

        # ==================================================
        # 2️⃣ Quality Report Sheet
        # ==================================================
        summary_df = pd.DataFrame({
            "Metric": list(quality_metrics.keys()),
            "Value": list(quality_metrics.values())
        })

        summary_df.to_excel(writer, sheet_name="Quality_Report", index=False)

        # ==================================================
        # 3️⃣ Recommendation Sheet
        # ==================================================
        if recommendations:
            if isinstance(recommendations, dict):
                rec_df = pd.DataFrame(
                    list(recommendations.items()),
                    columns=["Area", "Recommendation"]
                )
            else:
                rec_df = pd.DataFrame(
                    {"Recommendations": recommendations}
                )

            rec_df.to_excel(writer, sheet_name="Recommendations", index=False)

        # ==================================================
        # 4️⃣ Dashboard Sheet
        # ==================================================
        wb = writer.book
        ws_dash = wb.create_sheet("Dashboard")

        ws_dash["A1"] = "Enterprise Data Intelligence Dashboard"
        ws_dash["A1"].font = Font(size=16, bold=True)
        ws_dash["A1"].alignment = Alignment(horizontal="center")

        # KPIs
        ws_dash["A3"] = "Total Records:"
        ws_dash["B3"] = len(df_clean)

        ws_dash["A4"] = "Total Columns:"
        ws_dash["B4"] = len(df_clean.columns)

        ws_dash["A5"] = "Quality Score:"
        ws_dash["B5"] = quality_metrics.get("quality_score", "N/A")

        # ==================================================
        # 5️⃣ Age Distribution Chart (No Nulls)
        # ==================================================
        if "Age" in df_clean.columns:

            age_series = pd.to_numeric(df_clean["Age"], errors="coerce").dropna()

            if not age_series.empty:

                age_counts = age_series.value_counts().sort_index()
                age_df = age_counts.reset_index()
                age_df.columns = ["Age", "Count"]

                age_df.to_excel(writer, sheet_name="Temp_Age", index=False)
                ws_age = writer.sheets["Temp_Age"]

                chart = BarChart()
                chart.title = "Age Distribution"
                chart.y_axis.title = "Count"
                chart.x_axis.title = "Age"

                data = Reference(
                    ws_age,
                    min_col=2,
                    min_row=1,
                    max_row=len(age_df) + 1
                )

                categories = Reference(
                    ws_age,
                    min_col=1,
                    min_row=2,
                    max_row=len(age_df) + 1
                )

                chart.add_data(data, titles_from_data=True)
                chart.set_categories(categories)

                ws_dash.add_chart(chart, "A8")
        # ==================================================
        # 6️⃣ Missing Data Pie Chart
        # ==================================================
        missing_counts = df_clean.isna().sum()
        missing_df = missing_counts[missing_counts > 0].reset_index()
        missing_df.columns = ["Column", "Missing_Count"]

        if not missing_df.empty:

            missing_df.to_excel(writer, sheet_name="Temp_Missing", index=False)
            ws_missing = writer.sheets["Temp_Missing"]

            pie = PieChart()
            pie.title = "Missing Data Distribution"

            data = Reference(
                ws_missing,
                min_col=2,
                min_row=1,
                max_row=len(missing_df) + 1
            )

            labels = Reference(
                ws_missing,
                min_col=1,
                min_row=2,
                max_row=len(missing_df) + 1
            )

            pie.add_data(data, titles_from_data=True)
            pie.set_categories(labels)

            ws_dash.add_chart(pie, "J8")

        # ==================================================
        # 7️⃣ Auto Column Width
        # ==================================================
        for sheet in wb.worksheets:
            for col in sheet.columns:
                max_length = 0
                col_letter = get_column_letter(col[0].column)
                for cell in col:
                    try:
                        if cell.value:
                            max_length = max(
                                max_length,
                                len(str(cell.value))
                            )
                    except:
                        pass
                sheet.column_dimensions[col_letter].width = max_length + 2

        # ==================================================
        # 8️⃣ Hide Temp Sheets
        # ==================================================
        if "Temp_Age" in wb.sheetnames:
            wb["Temp_Age"].sheet_state = "hidden"

        if "Temp_Missing" in wb.sheetnames:
            wb["Temp_Missing"].sheet_state = "hidden"