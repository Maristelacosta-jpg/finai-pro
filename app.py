import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# ==================================
# CONFIGURAÇÃO DA PÁGINA
# ==================================

st.set_page_config(
    page_title="FinAI Pro",
    page_icon="💰",
    layout="wide"
)

# ==================================
# ESTILO CLARO PROFISSIONAL
# ==================================

st.markdown("""
<style>

.stApp {
    background-color: #f8fafc;
}

[data-testid="stSidebar"] {
    background-color: #ffffff;
    border-right: 1px solid #e5e7eb;
}

h1, h2, h3 {
    color: #111827;
}

div[data-testid="metric-container"] {
    background: white;
    border: 1px solid #e5e7eb;
    padding: 18px;
    border-radius: 16px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.08);
}

.block-container {
    padding-top: 2rem;
}

</style>
""", unsafe_allow_html=True)

# ==================================
# SIDEBAR
# ==================================

with st.sidebar:

    st.markdown("# 💰 FinAI Pro")
    st.caption("Copiloto Financeiro com IA")

    st.divider()

    pagina = st.radio(
        "Menu",
        [
            "🏠 Dashboard",
            "📊 Análise",
            "📈 Previsões",
            "⚙️ Configurações"
        ]
    )

# ==================================
# DASHBOARD
# ==================================

if pagina == "🏠 Dashboard":

    st.title("🚀 Dashboard Executivo")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "💰 Receita",
        "R$ 120.000",
        "+18%"
    )

    c2.metric(
        "📈 Lucro",
        "R$ 35.000",
        "+12%"
    )

    c3.metric(
        "👥 Clientes",
        "450",
        "+8%"
    )

    c4.metric(
        "🛒 Pedidos",
        "1.250",
        "+22%"
    )

    st.divider()

    vendas = pd.DataFrame({
        "Mês": ["Jan","Fev","Mar","Abr","Mai","Jun"],
        "Valor": [50000,70000,65000,90000,120000,140000]
    })

    fig = px.line(
        vendas,
        x="Mês",
        y="Valor",
        markers=True,
        title="Evolução das Vendas"
    )

    fig.update_layout(
        paper_bgcolor="white",
        plot_bgcolor="white",
        font_color="#111827"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🏆 Top Produtos")

        top_produtos = pd.DataFrame({
            "Produto": [
                "Notebook",
                "Mouse",
                "Teclado",
                "Monitor",
                "Impressora"
            ],
            "Vendas": [
                230,
                180,
                150,
                120,
                90
            ]
        })

        st.dataframe(
            top_produtos,
            use_container_width=True
        )

    with col2:
        st.subheader("🎯 Meta Mensal")

        st.progress(85)

        st.success(
            "85% da meta alcançada."
        )

# ==================================
# ANÁLISE
# ==================================

elif pagina == "📊 Análise":

    st.title("📊 Análise de Planilhas")

    arquivo = st.file_uploader(
        "Envie um arquivo Excel ou CSV",
        type=["xlsx", "csv"]
    )

    if arquivo:

        try:

            if arquivo.name.endswith(".csv"):
                df = pd.read_csv(arquivo)
            else:
                df = pd.read_excel(arquivo)

            st.success("Arquivo carregado com sucesso!")

            st.dataframe(
                df,
                use_container_width=True
            )

            colunas = df.select_dtypes(
                include=np.number
            ).columns

            if len(colunas):

                coluna = st.selectbox(
                    "Escolha uma coluna",
                    colunas
                )

                fig = px.histogram(
                    df,
                    x=coluna,
                    color_discrete_sequence=["#2563eb"]
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

        except Exception as erro:

            st.error(
                f"Erro ao processar arquivo: {erro}"
            )

# ==================================
# PREVISÕES
# ==================================

elif pagina == "📈 Previsões":

    st.title("📈 Previsão de Vendas")

    previsao = pd.DataFrame({

        "Mês": [
            "Jul",
            "Ago",
            "Set",
            "Out",
            "Nov",
            "Dez"
        ],

        "Previsão": [
            150000,
            170000,
            185000,
            210000,
            240000,
            280000
        ]
    })

    fig = px.bar(
        previsao,
        x="Mês",
        y="Previsão",
        color="Previsão",
        color_continuous_scale="Blues"
    )

    fig.update_layout(
        paper_bgcolor="white",
        plot_bgcolor="white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.success(
        "Tendência positiva para os próximos meses."
    )

# ==================================
# CONFIGURAÇÕES
# ==================================

elif pagina == "⚙️ Configurações":

    st.title("⚙️ Configurações")

    empresa = st.text_input(
        "Nome da Empresa"
    )

    moeda = st.selectbox(
        "Moeda",
        [
            "BRL",
            "USD",
            "EUR"
        ]
    )

    if st.button("Salvar Configurações"):

        st.success(
            "Configurações salvas com sucesso!"
        )
