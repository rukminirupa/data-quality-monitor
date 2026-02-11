def check_duplicates(df):
    duplicate_count = df.duplicated(subset=["transaction_id"]).sum()
    return duplicate_count


def check_null_percentage(df):
    total_cells = df.shape[0] * df.shape[1]
    null_cells = df.isnull().sum().sum()
    null_percentage = (null_cells / total_cells) * 100 if total_cells > 0 else 0
    return round(null_percentage, 2)


def check_negative_balance(df):
    if "balance" not in df.columns:
        return 0
    negative_balance_percentage = (
        (df["balance"] < 0).sum() / len(df) * 100
    ) if len(df) > 0 else 0
    return round(negative_balance_percentage, 2)