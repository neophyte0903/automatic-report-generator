import pandas as pd
from pandas.api.types import is_numeric_dtype,is_string_dtype


def handleMissingValues(df):
    for col in df.columns:
        if is_numeric_dtype(df[col]):
            df[col].fillna(0, inplace=True)
        elif is_string_dtype(df[col]):
            df[col].fillna('', inplace=True)
        return df

def standardizeData(df):
    for col in df.columns:
        if is_string_dtype(df[col]):
            df[col] = (
                df[col].astype(str)
                       .str.strip()
                       .str.lower()
                       .replace({"n/a": "", "na": "", "--": ""})
            )
        elif is_numeric_dtype(df[col]):
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)
    return df


def convertDates(df):
    for col in df.columns:
        if is_string_dtype(df[col]):
            df[col] = pd.to_datetime(df[col], errors="coerce")
    return df

def removeDuplicates(df):
    df.drop_duplicates(inplace=True)
    return df

def processData(df):
    df = handleMissingValues(df)
    df = standardizeData(df)
    df = convertDates(df)
    df = removeDuplicates(df)
    return df