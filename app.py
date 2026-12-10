import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

st.set_page_config(
    page_title="FinAI Pro",
    page_icon="💰",
    layout="wide"
)

# MENU LATERAL
with st.sidebar:
    st.title("💰 FinAI Pro")
    st.markdown("### Copiloto Financeiro")
    
    pagina = st.radio(
        "Navegação",
        [
            "Dashboard",
            "Análise de Dados",
            "Previsões",
            "Configurações"
        ]
    )

# DASHBOARD
if pagina == "Dashboard":

    st.title("🚀 Dashboard Executivo")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("💰 Receita", "R$ 120.000", "+18%")
    col2.metric("📈 Lucro", "R$ 35.000", "+12%")
    col3.metric("👥 Clientes", "450", "+8%")
    col4.metric("🛒 Pedidos", "1250", "+22%")

    st.markdown("---")

    dados = pd.DataFrame({
        "Mês": ["Jan","Fev","Mar","Abr","Mai","Jun"],
        "Vendas": [50,70,65,90,120,140]
    })

    fig = px.line(
        dados,
        x="Mês",
        y="Vendas",
        markers=True,
        title="Evolução das Vendas"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ANÁLISE DE DADOS
elif pagina == "Análise de Dados":

    st.title("📊 Análise Financeira")

    arquivo = st.file_uploader(
        "Carregue uma planilha Excel ou CSV",
        type=["xlsx", "csv"]
    )

    if arquivo:

        try:

            if arquivo.name.endswith(".csv"):
                df = pd.read_csv(arquivo)
            else:
                df = pd.read_excel(arquivo)

            st.success("Arquivo carregado com sucesso!")

            st.dataframe(df)

            st.metric(
                "Quantidade de Registros",
                len(df)
            )

            colunas_numericas = df.select_dtypes(
                include=np.number
            ).columns

            if len(colunas_numericas) > 0:

                coluna = st.selectbox(
                    "Escolha uma coluna",
                    colunas_numericas
                )

                fig = px.histogram(
                    df,
                    x=coluna,
                    title=f"Análise de {coluna}"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            else:
                st.warning(
                    "Não encontrei colunas numéricas."
                )

        except Exception as erro:
            st.error(str(erro))

# PREVISÕES
elif pagina == "Previsões":

    st.title("📈 Previsão de Vendas")

    meses = [
        "Jul",
        "Ago",
        "Set",
        "Out",
        "Nov",
        "Dez"
    ]

    previsao = [
        150,
        165,
        180,
        195,
        210,
        230
    ]

    df_prev = pd.DataFrame({
        "Mês": meses,
        "Previsão": previsao
    })

    fig = px.bar(
        df_prev,
        x="Mês",
        y="Previsão",
        color="Previsão",
        title="Previsão dos Próximos Meses"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.success(
        "Previsão gerada com base na tendência atual."
    )

# CONFIGURAÇÕES
elif pagina == "Configurações":

    st.title("⚙️ Configurações")

    st.text_input(
        "Nome da Empresa"
    )

    st.selectbox(
        "Moeda",
        ["BRL", "USD", "EUR"]
    )

    st.button(
        "Salvar Configurações"
    )
