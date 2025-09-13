import matplotlib.pyplot as plt
import pandas as pd

from pandas import DataFrame

def sales_charts(df: DataFrame):
    figs=[]
    fig1,ax1=plt.subplots()
    df['date']=pd.to_datetime(df['date'])
    rev_trend = df.groupby('date')['amount'].sum()
    rev_trend.plot(ax=ax1, marker='o')
    ax1.set_title("Revenue Trend")
    ax1.set_xlabel("Date")
    ax1.set_ylabel("Revenue")
    figs.append(fig1)

    # Revenue by region
    fig2, ax2 = plt.subplots()
    df.groupby('region')['amount'].sum().plot(kind='bar', ax=ax2)
    ax2.set_title("Revenue by Region")
    ax2.set_xlabel("Region")
    ax2.set_ylabel("Revenue")
    figs.append(fig2)

    # Top products
    fig3, ax3 = plt.subplots()
    df.groupby('product')['amount'].sum().sort_values().plot(kind='barh', ax=ax3)
    ax3.set_title("Top Products by Revenue")
    figs.append(fig3)


    return figs


def hr_charts(df: pd.DataFrame):
    figs = []

    # Headcount by department
    fig1, ax1 = plt.subplots()
    df['dept'].value_counts().plot(kind='bar', ax=ax1)
    ax1.set_title("Headcount by Department")
    ax1.set_xlabel("Department")
    ax1.set_ylabel("Employees")
    figs.append(fig1)

    # Salary distribution
    fig2, ax2 = plt.subplots()
    df['salary'].plot(kind='hist', bins=10, ax=ax2)
    ax2.set_title("Salary Distribution")
    ax2.set_xlabel("Salary")
    figs.append(fig2)

    return figs


def finance_charts(df: pd.DataFrame):
    figs = []

    # Budget vs Actual per department
    fig1, ax1 = plt.subplots()
    df.groupby('department')[['budget','actual']].sum().plot(kind='bar', ax=ax1)
    ax1.set_title("Budget vs Actual by Department")
    figs.append(fig1)

    return figs