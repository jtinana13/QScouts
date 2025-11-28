import pandas as pd

def load_and_convert_to_csv(excel_path, csv_path):
    # Read Excel without assuming headers
    df_raw = pd.read_excel(excel_path, header=None)

    # Find which row contains the real header
    header_row = None
    for i, row in df_raw.iterrows():
        if "SU Name " in row.values:
            header_row = i
            break

    if header_row is None:
        raise ValueError("Couldn't find header row containing 'SU Name'")

    # Read the file again using the correct header row
    df = pd.read_excel(excel_path, header=header_row)

    # Drop completely empty columns
    df = df.dropna(axis=1, how='all')

    # Clean column names (remove newlines and extra spaces)
    df.columns = df.columns.str.replace('\n', ' ', regex=False).str.strip()

    # Clean money columns (remove $, commas, convert to float)
    money_cols = [c for c in df.columns if 'Paid' in c or 'Due' in c or 'DOC' in c]
    for col in money_cols:
        df[col] = (
            df[col].astype(str)
            .str.replace(r'[^0-9.\-]', '', regex=True)
            .replace('', 0)
            .astype(float)
        )

    # Export to CSV
    df.to_csv(csv_path, index=False)
    print(f"✅ Cleaned data saved to {csv_path}")

if __name__ == "__main__":
    excel_path = "./data/Youth Sales 24_25.xlsx"   # <-- change this to your file name
    csv_path = "./data/Youth Sales 24_25_cleaned.csv"
    load_and_convert_to_csv(excel_path, csv_path)
