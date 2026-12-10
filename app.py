import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# ==========================================
# CONFIGURAÇÃO
# ==========================================

st.set_page_config(
    page_title="FinAI Pro",
    page_icon="💰",
    layout="wide"
)

# ==========================================
# ESTILO PREMIUM
# ==========================================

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
    background: linear-gradient(
        135deg,
        #2563eb 0%,
        #4f46e5 50%,
        #7c3aed 100%
    );

    color: white;
    padding: 20px;
    border-radius: 18px;
    border: none;

    box-shadow:
        0 10px 25px rgba(79,70,229,0.25);
}

.block-container {
    padding-top: 2rem;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR
# ==========================================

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

# ==========================================
# DASHBOARD
# ==========================================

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
        line_shape="spline",
        title="📈 Evolução das Vendas"
    )

    fig.update_traces(
        line=dict(color="#4f46e5", width=4)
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
            "Produto":[
                "Notebook",
                "Monitor",
                "Mouse",
                "Teclado",
                "Impressora"
            ],
            "Vendas":[
                230,
                180,
                160,
                140,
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
            "85% da meta atingida."
        )

# ==========================================
# ANÁLISE
# ==========================================

elif pagina == "📊 Análise":

    st.title("📊 Análise Inteligente")

    arquivo = st.file_uploader(
        "Envie Excel ou CSV",
        type=["xlsx", "csv"]
    )

    if arquivo:

        try:

            if arquivo.name.endswith(".csv"):
                df = pd.read_csv(arquivo)

            else:
                df = pd.read_excel(arquivo)

            st.success(
                "✅ Arquivo carregado com sucesso"
            )

            st.dataframe(
                df,
                use_container_width=True
            )

            colunas = df.select_dtypes(
                include=np.number
            ).columns

            if len(colunas):

                coluna = st.selectbox(
                    "Selecione uma coluna",
                    colunas
                )

                fig = px.histogram(
                    df,
                    x=coluna,
                    color_discrete_sequence=[
                        "#4f46e5"
                    ]
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

        except Exception as erro:

            st.error(str(erro))

# ==========================================
# PREVISÕES
# ==========================================

elif pagina == "📈 Previsões":

    st.title("📈 Previsão Financeira")

    previsao = pd.DataFrame({

        "Mês":[
            "Jul",
            "Ago",
            "Set",
            "Out",
            "Nov",
            "Dez"
        ],

        "Valor":[
            150000,
            170000,
            190000,
            210000,
            240000,
            280000
        ]
    })

    fig = px.bar(
        previsao,
        x="Mês",
        y="Valor",
        color="Valor",
        color_continuous_scale="purples"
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
        "🚀 Tendência positiva de crescimento."
    )

# ==========================================
# CONFIGURAÇÕES
# ==========================================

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

    tema = st.selectbox(
        "Tema",
        [
            "Claro",
            "Escuro"
        ]
    )

    if st.button(
        "Salvar Configurações"
    ):

        st.success(
            "✅ Configurações salvas!"
        )
