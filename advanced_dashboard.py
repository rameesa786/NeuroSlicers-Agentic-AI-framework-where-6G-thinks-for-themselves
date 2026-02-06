# -*- coding: utf-8 -*-
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="NeuroSlicers Dashboard", layout="wide")

st.title("NeuroSlicers 6G AI Dashboard")

st.markdown("Welcome to the NeuroSlicers dashboard. Visualize ray tracing or network slicing results with filters and plots.")

uploaded_file = st.file_uploader("Upload your CSV file", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    df.columns = df.columns.str.strip()  # clean hidden spaces
    st.subheader("Data Preview")
    st.dataframe(df.head())
    st.write("Columns found:", df.columns.tolist())

    # auto detect which label column to use
    if 'Request_Label' in df.columns:
        col_name = 'Request_Label'
    elif 'Ground Truth' in df.columns:
        col_name = 'Ground Truth'
    else:
        st.error("Neither 'Request_Label' nor 'Ground Truth' found! Columns are: {}".format(df.columns.tolist()))
        st.stop()

    st.sidebar.header("Filters")
    labels = df[col_name].unique()
    selected_labels = st.sidebar.multiselect("Request Labels", labels, default=labels)
    cqi_min = int(df['CQI'].min())
    cqi_max = int(df['CQI'].max())

    if cqi_min == cqi_max:
        selected_cqi = cqi_min
    else:
        selected_cqi = st.sidebar.slider("Minimum CQI", cqi_min, cqi_max, cqi_min)


    filtered = df[(df[col_name].isin(selected_labels)) & (df['CQI'] >= selected_cqi)]

    st.write(f"Showing {len(filtered)} records")

    # scatter plot: works only if X and Y columns exist
    if 'X' in df.columns and 'Y' in df.columns:
        fig = px.scatter(filtered, x="X", y="Y", color="CQI", title="RX Positions by CQI")
        st.plotly_chart(fig, use_container_width=True)

    cqi_counts = filtered['CQI'].value_counts().sort_index()
    st.bar_chart(cqi_counts)

    label_counts = filtered[col_name].value_counts()
    fig2 = px.pie(values=label_counts.values, names=label_counts.index, title="Request Label Distribution")
    st.plotly_chart(fig2, use_container_width=True)

    # histogram: works only if SNR_dB exists
    if 'SNR_dB' in df.columns:
        fig3 = px.histogram(filtered, x="SNR_dB", nbins=20, title="SNR Distribution")
        st.plotly_chart(fig3, use_container_width=True)

    csv = filtered.to_csv(index=False).encode('utf-8')
    st.download_button("Download Filtered Data", data=csv, file_name="filtered.csv", mime="text/csv")
else:
    st.info("Please upload your CSV file.")
