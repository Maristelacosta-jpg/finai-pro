import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="FinAI Pro",
    page_icon="💰",
    layout="wide"
)

st.title("💰 FinAI Pro")
st.subheader("Copiloto Financeiro com IA")

arquivo = st.file_uploader(
    "Envie uma planilha Excel",
    type=["xlsx", "csv"]
)

if arquivo:

    if arquivo.name.endswith(".csv"):
        df = pd.read_csv(arquivo)
    else:
        df = pd.read_excel(arquivo)

    st.success("Arquivo carregado com sucesso!")

    st.dataframe(df)

    col1, col2 = st.columns(2)

    col1.metric(
        "Total de registros",
        len(df)
    )

    col2.metric(
        "Colunas",
        len(df.columns)
    )

    coluna = st.selectbox(
        "Escolha uma coluna numérica",
        df.select_dtypes(include="number").columns
    )

    fig = px.histogram(
        df,
        x=coluna,
        color_discrete_sequence=["#00D4FF"]
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
