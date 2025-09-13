import streamlit as st
import pandas as pd
import io
import os
import tempfile

from data_ingest import loadData
from processData import handleMissingValues,standardizeData,convertDates,removeDuplicates
from analyzeKPI import salesKPI,HRKPI,financeKPI
from visualization import sales_charts,hr_charts,finance_charts
from report_genrator import create_report


st.set_page_config(page_title="Automatic Report Generator", layout="wide")
st.title("Automatic Report Generator")

# =======1.upload=========
uploaded = st.file_uploader("upload your dataset", type=['csv', 'xlsx'])

if uploaded:
    df = loadData(uploaded, uploaded.name)
    st.subheader('Show Data Preview')
    st.dataframe(df.head())

    st.subheader('Show Data Info')
    info_buffer = io.StringIO()
    df.info(buf=info_buffer)
    st.text(info_buffer.getvalue())

    st.subheader('Show Data Description')
    st.dataframe(df.describe())

    st.subheader('preprocessing data')
    col1, col2 = st.columns(2)
    with col1:
        do_missing = st.checkbox("Handle missing values")
        do_standardize = st.checkbox("Standardize data")
    with col2:
        do_dates = st.checkbox("Convert date columns")
        do_dedup = st.checkbox("Remove duplicates")

    if 'df_clean' not in st.session_state:
        st.session_state.df_clean = None

    if st.button("Run Preprocessing"):
        df_clean = df.copy()
        if do_missing:
            df_clean = handleMissingValues(df_clean)
        if do_standardize:
            df_clean = standardizeData(df_clean)
        if do_dates:
            df_clean = convertDates(df_clean)
        if do_dedup:
            df_clean = removeDuplicates(df_clean)
        
        st.session_state.df_clean = df_clean

        st.success("Preprocessing completed!")
        st.dataframe(df_clean.head())

        st.subheader('Show Data Description')
        st.dataframe(df_clean.describe())

    if "df_clean" in st.session_state:
        df_clean = st.session_state["df_clean"]
        st.subheader("Compute KPIs")
        dataset_type = st.selectbox("Select dataset type", ["sales", "HR", "finance"])

        # --- Dynamic column selection ---
        cols = list(df_clean.columns)

        if dataset_type == "sales":
            revenue_col = st.selectbox("Revenue column", df_clean.select_dtypes("number").columns)
            region_col = st.selectbox("Region column (optional)", [None] + cols)
            product_col = st.selectbox("Product column (optional)", [None] + cols)

            if st.button("Generate KPIs"):
                kpis = salesKPI(df_clean, revenue_col, region_col, product_col)
                st.json(kpis)

        elif dataset_type == "HR":
            emp_col = st.selectbox("Employee ID column", cols)
            salary_col = st.selectbox("Salary column", df_clean.select_dtypes("number").columns)
            attrition_col = st.selectbox("Attrition column", cols)

            if st.button("Generate KPIs"):
                kpis = HRKPI(df_clean, emp_col, salary_col, attrition_col)
                st.json(kpis)

        else:  # finance
            budget_col = st.selectbox("Budget column", df_clean.select_dtypes("number").columns)
            actual_col = st.selectbox("Actual column", cols)

            if st.button("Generate KPIs"):
                kpis = financeKPI(df_clean, budget_col, actual_col)
                st.session_state.kpis=kpis
                st.subheader("KPIs")
                st.json(kpis)

        if "df_clean" in st.session_state:
            df_clean = st.session_state["df_clean"]

            st.subheader("Visualizations")
            if st.button("Generate Visualizations"):
                try:
                    if dataset_type == "sales":
                        charts = sales_charts(df_clean)
                        st.session_state.charts=charts
                    elif dataset_type == "HR":
                        charts = hr_charts(df_clean)
                        st.session_state.charts=charts
                    else:  # finance
                        charts = finance_charts(df_clean)
                        st.session_state.charts=charts

                    if charts:
                        for fig in charts:
                            st.pyplot(fig)
                    else:
                        st.warning(f"No {dataset_type} charts generated.")
                except Exception as e:
                    st.error(f"Error generating charts: {str(e)}")



             # Generate Final Report
            if st.session_state.get("charts") and st.session_state.get("kpis"):


                if st.button("Generate Report"):
                    temp_dir=tempfile.mkdtemp()
                    st.session_state.temp_dir=temp_dir


                    # save chart images
                    img_paths=[]
                    for i,fig in enumerate(st.session_state.charts):
                        p = os.path.join(st.session_state.temp_dir, f"chart_{i}.png")
                        fig.savefig(p)
                        img_paths.append(p)

                    pdf_path=os.path.join(st.session_state.temp_dir,"report.pdf")
                    create_report(st.session_state.kpis,img_paths,pdf_path)
                    st.session_state.pdf_path=pdf_path

                    st.success("Report generated successfully!")

                if st.session_state.get("pdf_path"):
                    with open(st.session_state.pdf_path, "rb") as f:
                        st.download_button("Download Report",
                               f,
                               file_name="final_report.pdf",
                               mime="application/pdf")   
                