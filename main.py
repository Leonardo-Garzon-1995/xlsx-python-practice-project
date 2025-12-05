import pandas as pd
from datetime import datetime

df = pd.read_excel("python-test.xlsx")

def update_protocol(df: pd.DataFrame, name: str, new_protocol: str) -> pd.DataFrame:
    df = df.copy()
    mask = df["Nomen"] == name
    df.loc[mask, "Protocolo"] = new_protocol
    return df



def add_age_column(df: pd.DataFrame, as_of=None) -> pd.DataFrame:
    df = df.copy()
    df["Natus"] = pd.to_datetime(df["Natus"])

    if as_of is None:
        as_of = datetime.today()

    df["Age"] = (as_of.date() - df["Natus"].dt.date).days // 365
    return df


def filter_expiring_before(df: pd.DataFrame, limit_date: str) -> pd.DataFrame:
    """
    limit_date: string like '2027-01-15' or '2026-12-31'
    """
    df = df.copy()
    df["Valet Usque"] = pd.to_datetime(df["Valet Usque"])
    limit = pd.to_datetime(limit_date)
    return df[df["Valet Usque"] < limit]

def count_by_protocol(df: pd.DataFrame) -> pd.Series:
    return df["Protocolo"].value_counts()




print(df.columns)