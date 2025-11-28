import pandas as pd

def aggregate_sales_by_su(csv_path, output_path):
    # Load the cleaned CSV
    df = pd.read_csv(csv_path)

    # Normalize column names
    df.columns = df.columns.str.strip()

    # Make sure numeric columns are numeric
    df["DOC Total"] = pd.to_numeric(df.get("DOC Total", 0), errors="coerce").fillna(0)
    df["Total"] = pd.to_numeric(df.get("Total", 0), errors="coerce").fillna(0)

    # Calculate in-person sales (Total - DOC)
    df["In Person Sales"] = df["Total"] - df["DOC Total"]

    # Group by SU number (and SU Name for readability)
    grouped = (
        df.groupby(["SU #", "SU Name"], as_index=False)
        .agg({
            "DOC Total": "sum",
            "In Person Sales": "sum",
            "Total": "sum"
        })
        .rename(columns={
            "DOC Total": "Online Sales",
            "In Person Sales": "In-Person Sales",
            "Total": "Total Sales"
        })
    )

    # Save the results to CSV
    grouped.to_csv(output_path, index=False)
    print(f"✅ Aggregated sales saved to {output_path}")

if __name__ == "__main__":
    input_csv = "./data/Youth Sales 24_25_cleaned.csv"
    output_csv = "./data/su_sales_24_25_summary.csv"
    aggregate_sales_by_su(input_csv, output_csv)
