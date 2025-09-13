# analyzeKPI.py
import pandas as pd

def salesKPI(df, revenue_col, region_col=None, product_col=None):
    kpis = {}
    kpis["total sales"] = int(df[revenue_col].sum())
    if region_col:
        kpis["top region"] = df.groupby(region_col)[revenue_col].sum().idxmax()
    if product_col:
        kpis["top product"] = df.groupby(product_col)[revenue_col].sum().idxmax()
    return kpis

def HRKPI(df, emp_col, salary_col, attrition_col):
    kpis = {}
    kpis["total employees"] = df[emp_col].nunique()
    kpis["average salary"] = float(df[salary_col].mean())
    kpis["attrition %"] = (
        pd.to_numeric(df[attrition_col], errors="coerce").mean() * 100
    )
    return kpis

def financeKPI(df, budget_col, actual_col):
    kpis = {}
    kpis["total budget"] = float(df[budget_col].sum())
    kpis["total actual"] = pd.to_numeric(df[actual_col], errors="coerce").sum()
    return kpis
