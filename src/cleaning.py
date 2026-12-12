import pandas as pd

def clean_data(df):
    """
    Cleans transaction dataset and returns
    cleaned dataframe plus cleaning log.
    """

    log = []

    duplicates = df.duplicated().sum()
    df = df.drop_duplicates()

    log.append(
        f"Removed {duplicates} duplicate rows"
    )

    missing_before = df.isnull().sum().sum()

    df = df.fillna(method="ffill")

    log.append(
        f"Handled {missing_before} missing values"
    )

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    return df, pd.DataFrame(
        {"Cleaning_Log": log}
    )
