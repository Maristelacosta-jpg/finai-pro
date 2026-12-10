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
        
