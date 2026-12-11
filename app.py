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
# ESTADO DA SESSÃO (PERSISTÊNCIA DE CONFIGURAÇÕES)
# ==========================================
if "tema" not in st.session_state:
    st.session_state.tema = "Claro"
if "empresa" not in st.session_state:
    st.session_state.empresa = "Minha Empresa S.A."
if "moeda" not in st.session_state:
    st.session_state.moeda = "BRL"

# ==========================================
# DEFINIÇÃO DE CORES POR TEMA
# ==========================================
if st.session_state.tema == "Claro":
    bg_app = "#f8fafc"
    bg_sidebar = "#ffffff"
    border_sidebar = "#e5e7eb"
    text_main = "#111827"
    text_muted = "#374151"
    input_bg = "#ffffff"
    input_border = "#cbd5e1"
    plotly_template = "plotly_white"
else:
    bg_app = "#0f172a"
    bg_sidebar = "#1e293b"
    border_sidebar = "#334155"
    text_main = "#f8fafc"
    text_muted = "#cbd5e1"
    input_bg = "#1e293b"
    input_border = "#475569"
    plotly_template = "plotly_dark"

# ==========================================
# CSS PREMIUM COM CONTRASTE CORRIGIDO
# ==========================================
st.markdown(
    f"""
    <style>
        .stApp {{
            background-color: {bg_app};
            color: {text_main};
        }}
        [data-testid="stSidebar"] {{
            background-color: {bg_sidebar};
            border-right: 1px solid {border_sidebar};
        }}
        h1, h2, h3, h4, p, span, label, div[data-testid="stMarkdownContainer"] {{
            color: {text_main} !important;
        }}
        .stCaption {{
            color: {text_muted} !important;
        }}
        div[data-testid="metric-container"] {{
            background: linear-gradient(135deg, #2563eb 0%, #4f46e5 50%, #7c3aed 100%);
            padding: 20px;
            border-radius: 18px;
            border: none;
            box-shadow: 0 10px 25px rgba(79, 70, 229, 0.25);
        }}
        div[data-testid="metric-container"] * {{
            color: #ffffff !important;
        }}
        .stTextInput input, .stSelectbox div[data-baseweb="select"] > div {{
            background-color: {input_bg} !important;
            color: {text_main} !important;
            border: 1px solid {input_border} !important;
        }}
        .stButton > button {{
            background-color: #4f46e5 !important;
            color: #ffffff !important;
            border: none;
            border-radius: 8px;
            padding: 0.5rem 1.25rem;
            font-weight: 600;
        }}
        .stButton > button p {{
            color: #ffffff !important;
        }}
        .block-container {{
            padding-top: 2rem;
        }}
    </style>
    """,
    unsafe_allow_html=True
)

# ==========================================
# SIDEBAR
# ==========================================
with st.sidebar:
    st.markdown("# 💰 FinAI Pro")
    st.caption(f"Copiloto Financeiro • {st.session_state.empresa}")
    st.divider()
    pagina = st.radio(
        "Menu",
        ["🏠 Dashboard", "📊 Análise", "📈 Previsões", "⚙️ Configurações"]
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
        title="📈 Evolução das Vendas",
        template=plotly_template
    )
    fig_linha.update_traces(line=dict(color="#4f46e5", width=4))
    st.plotly_chart(fig_linha, use_container_width=True)

    st.divider()

    vendas_produto = pd.DataFrame({
        "Produto": ["Notebook", "Monitor", "Mouse", "Teclado", "Impressora"],
        "Valor": [230, 180, 150, 120, 90]
    })
    col1, col2 = st.columns(2)

    with col1:
        fig_pizza = px.pie(
            vendas_produto,
            names="Produto",
            values="Valor",
            title="🥧 Participação por Produto",
            hole=0.45,
            color_discrete_sequence=px.colors.sequential.Purples,
            template=plotly_template
        )
        st.plotly_chart(fig_pizza, use_container_width=True)

    with col2:
        fig_barra = px.bar(
            vendas_produto,
            x="Produto",
            y="Valor",
            color="Valor",
            title="📊 Vendas por Produto",
            color_continuous_scale="purples",
            template=plotly_template
        )
        st.plotly_chart(fig_barra, use_container_width=True)

    st.divider()
    col3, col4 = st.columns(2)
    with col3:
        st.subheader("🏆 Top Produtos")
        st.dataframe(vendas_produto, use_container_width=True)
    with col4:
        st.subheader("🎯 Meta Mensal")
        st.progress(85)
        st.success("85% da meta atingida.")

# ==========================================
# ANÁLISE
# ==========================================
elif pagina == "📊 Análise":
    st.title("📊 Análise Inteligente")
    st.info("Faça upload de um arquivo Excel (.xlsx) ou CSV.")
    arquivo = st.file_uploader("Selecione seu arquivo", type=["xlsx", "csv"])

    if arquivo:
        try:
            if arquivo.name.endswith(".csv"):
                df = pd.read_csv(arquivo)
            else:
                df = pd.read_excel(arquivo)

            st.success("Arquivo carregado com sucesso!")
            st.dataframe(df, use_container_width=True)

            numericas = df.select_dtypes(include=np.number).columns
            if len(numericas):
                coluna = st.selectbox("Escolha uma coluna numérica", numericas)
                fig = px.histogram(
                    df,
                    x=coluna,
                    color_discrete_sequence=["#4f46e5"],
                    template=plotly_template
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.warning("Nenhuma coluna numérica encontrada.")
        except Exception as erro:
            st.error(f"Erro: {erro}")

# ==========================================
# PREVISÕES
# ==========================================
elif pagina == "📈 Previsões":
    st.title("📈 Previsão Financeira")
    previsao = pd.DataFrame({
        "Mês": ["Jul", "Ago", "Set", "Out", "Nov", "Dez"],
        "Valor": [150000, 170000, 190000, 210000, 240000, 280000]
    })
    fig_prev = px.bar(
        previsao,
        x="Mês",
        y="Valor",
        color="Valor",
        color_continuous_scale="purples",
        title="Previsão de Receitas",
        template=plotly_template
    )
    st.plotly_chart(fig_prev, use_container_width=True)
    st.success("🚀 Tendência positiva de crescimento.")

# ==========================================
# CONFIGURAÇÕES
# ==========================================
elif pagina == "⚙️ Configurações":
    st.title("⚙️ Configurações")

    empresa_input = st.text_input("Nome da Empresa", value=st.session_state.empresa)
    moeda_input = st.selectbox(
        "Moeda",
        ["BRL", "USD", "EUR"],
        index=["BRL", "USD", "EUR"].index(st.session_state.moeda)
    )
    tema_input = st.selectbox(
        "Tema",
        ["Claro", "Escuro"],
        index=["Claro", "Escuro"].index(st.session_state.tema)
    )

    if st.button("Salvar Configurações"):
        st.session_state.empresa = empresa_input
        st.session_state.moeda = moeda_input
        st.session_state.tema = tema_input
        st.success("Configurações salvas com sucesso!")
        st.rerun()
