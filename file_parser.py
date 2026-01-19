import pandas as pd
from typing import Dict, Any

class FileParserError(Exception):
    pass

def parse_file(file_path: str) -> Dict[str, Any]:
    try:
        if file_path.endswith(".csv"):
            df = pd.read_csv(file_path)
        elif file_path.endswith((".xlsx", ".xls")):
            df = pd.read_excel(file_path)
        else:
            raise FileParserError("Unsupported file format")

        if df.empty:
            raise FileParserError("Uploaded file is empty")

        original_columns = df.columns.tolist()

        date_columns = []

        for col in df.columns:
            parsed_dates = pd.to_datetime(
                df[col],
                errors="coerce"
            )

            is_numeric = pd.to_numeric(df[col], errors='coerce').notna().all()
            name_has_date = any(k in col.lower() for k in ["date", "time", "month", "year", "timestamp"])

            if (parsed_dates.notna().mean() > 0.6) and (not is_numeric or name_has_date):
                date_columns.append(col)
                df[col] = parsed_dates

        df_clean = df.drop(columns=date_columns, errors="ignore")

        numeric_df = pd.DataFrame()

        for col in df_clean.columns:
            coerced = pd.to_numeric(df_clean[col], errors="coerce")
            if coerced.notna().sum() > 0:
                numeric_df[col] = coerced

        if numeric_df.empty:
            raise FileParserError(
                "No numeric columns found after cleaning"
            )

        dropped_columns = list(
            set(original_columns) - set(numeric_df.columns)
        )

        return {
            "dataframe": numeric_df,
            "metadata": {
                "rows": len(numeric_df),
                "columns": numeric_df.columns.tolist(),
                "date_columns": date_columns,
                "dropped_columns": dropped_columns,
            },
        }

    except Exception as e:
        raise FileParserError(str(e))
