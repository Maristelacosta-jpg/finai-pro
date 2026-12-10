import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# ==========================================
# CONFIGURAÇÃO DA PÁGINA
# ==========================================

st.set_page_config(
    page_title="FinAI Pro",
    page_icon="💰",
    layout="wide"
)

# ==========================================
# CSS PREMIUM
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
    box-shadow: 0 10px 25px rgba(79,70,229,0.25);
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

    c1.metric("💰 Receita", "R$ 120.000", "+18%")
    c2.metric("📈 Lucro", "R$ 35.000", "+12%")
    c3.metric("👥 Clientes", "450", "+8%")
    c4.metric("🛒 Pedidos", "1.250", "+22%")

    st.divider()

    # GRÁFICO DE LINHA

    vendas = pd.DataFrame({
        "Mês": ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun"],
        "Valor": [50000, 70000, 65000, 90000, 120000, 140000]
    })

    fig_linha = px.line(
        vendas,
        x="Mês",
        y="Valor",
        markers=True,
        line_shape="spline",
        title="📈 Evolução das Vendas"
    )

    fig_linha.update_traces(
        line=dict(
            color="#4f46e5",
            width=4
        )
    )

    st.plotly_chart(
        fig_linha,
        use_container_width=True
    )

    st.divider()

    # DADOS DOS PRODUTOS

    vendas_produto = pd.DataFrame({
        "Produto": [
            "Notebook",
            "Monitor",
            "Mouse",
            "Teclado",
            "Impressora"
        ],
        "Valor": [
            230,
            180,
            150,
            120,
            90
        ]
    })

    col1, col2 = st.columns(2)

    # GRÁFICO DE PIZZA

    with col1:

        fig_pizza = px.pie(
            vendas_produto,
            names="Produto",
            values="Valor",
            title="🥧 Participação por Produto",
            hole=0.45,
            color_discrete_sequence=px.colors.sequential.Purples
        )

        st.plotly_chart(
            fig_pizza,
            use_container_width=True
        )

    # GRÁFICO DE BARRAS

    with col2:

        fig_barra = px.bar(
            vendas_produto,
            x="Produto",
            y="Valor",
            color="Valor",
            title="📊 Vendas por Produto",
            color_continuous_scale="purples"
        )

        st.plotly_chart(
            fig_barra,
            use_container_width=True
        )

    st.divider()

    col3, col4 = st.columns(2)

    with col3:

        st.subheader("🏆 Top Produtos")

        st.dataframe(
            vendas_produto,
            use_container_width=True
        )

    with col4:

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

    st.info(
        "Faça upload de um arquivo Excel (.xlsx) ou CSV."
    )

    arquivo = st.file_uploader(
        "Selecione seu arquivo",
        type=["xlsx", "csv"]
    )

    if arquivo:

        try:

            if arquivo.name.endswith(".csv"):
                df = pd.read_csv(arquivo)
            else:
                df = pd.read_excel(arquivo)

            st.success(
                "Arquivo carregado com sucesso!"
            )

            st.dataframe(
                df,
                use_container_width=True
            )

            numericas = df.select_dtypes(
                include=np.number
            ).columns

            if len(numericas):

                coluna = st.selectbox(
                    "Escolha uma coluna numérica",
                    numericas
                )

                fig = px.histogram(
                    df,
                    x=coluna,
                    color_discrete_sequence=["#4f46e5"]
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            else:

                st.warning(
                    "Nenhuma coluna numérica encontrada."
                )

        except Exception as erro:

            st.error(
                f"Erro: {erro}"
            )

# ==========================================
# PREVISÕES
# ==========================================

elif pagina == "📈 Previsões":

    st.title("📈 Previsão Financeira")

    previsao = pd.DataFrame({

        "Mês": [
            "Jul",
            "Ago",
            "Set",
            "Out",
            "Nov",
            "Dez"
        ],

        "Valor": [
            150000,
            170000,
            190000,
            210000,
            240000,
            280000
        ]
    })

    fig_prev = px.bar(
        previsao,
        x="Mês",
        y="Valor",
        color="Valor",
        color_continuous_scale="purples",
        title="Previsão de Receitas"
    )

    st.plotly_chart(
        fig_prev,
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
        ["BRL", "USD", "EUR"]
    )

    tema = st.selectbox(
        "Tema",
        ["Claro", "Escuro"]
    )

    if st.button("Salvar Configurações"):

        st.success(
            "Configurações salvas com sucesso!"
        )
