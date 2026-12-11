import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# 1. Configuração da Página
st.set_page_config(
    page_title="FinAI Pro",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. CSS Customizado (Paleta Moderna: Slate Escuro + Fundo Claro + Destaques Indigo/Esmeralda)
st.markdown("""
<style>
    /* Fundo principal da aplicação */
    .stApp {
        background-color: #F8FAFC;
        color: #0F172A;
    }

    /* Sidebar Escura */
    [data-testid="stSidebar"] {
        background-color: #0F172A;
        border-right: 1px solid #1E293B;
    }
    [data-testid="stSidebar"] * {
        color: #F1F5F9 !important;
    }
    [data-testid="stSidebar"] .stCaption {
        color: #94A3B8 !important;
    }

    /* Estilização do Menu Radio na Sidebar */
    [data-testid="stSidebar"] div[role="radiogroup"] > label {
        background-color: transparent;
        padding: 10px 14px;
        border-radius: 8px;
        margin-bottom: 4px;
        transition: background-color 0.2s;
    }
    [data-testid="stSidebar"] div[role="radiogroup"] > label:hover {
        background-color: #1E293B;
    }

    /* Cards de KPI Customizados */
    .kpi-card {
        background-color: #FFFFFF;
        padding: 20px 22px;
        border-radius: 12px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 4px 6px -1px rgba(15, 23, 42, 0.05);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .kpi-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 15px -3px rgba(15, 23, 42, 0.08);
    }
    .kpi-title {
        color: #64748B;
        font-size: 0.9rem;
        font-weight: 600;
        margin-bottom: 8px;
        display: flex;
        align-items: center;
        gap: 6px;
    }
    .kpi-value {
        color: #0F172A;
        font-size: 1.85rem;
        font-weight: 700;
        margin-bottom: 10px;
        line-height: 1.2;
    }
    .kpi-badge-pos {
        display: inline-block;
        background-color: #ECFDF5;
        color: #059669;
        padding: 4px 10px;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 600;
    }
    .kpi-badge-neg {
        display: inline-block;
        background-color: #FEF2F2;
        color: #DC2626;
        padding: 4px 10px;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 600;
    }

    /* Containers dos Gráficos */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF;
        border-radius: 12px;
        border: 1px solid #E2E8F0 !important;
        box-shadow: 0 4px 6px -1px rgba(15, 23, 42, 0.05);
        padding: 12px;
    }

    /* Títulos */
    h1, h2, h3 {
        color: #0F172A !important;
        font-weight: 700 !important;
    }
</style>
""", unsafe_allow_html=True)

# 3. Dados Simulados (Base do Dashboard)
df_vendas = pd.DataFrame({
    "Mês": ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun"],
    "Valor": [65000, 78000, 74000, 95000, 102000, 138000],
    "Custos": [42000, 48000, 46000, 58000, 61000, 79000]
})

df_produtos = pd.DataFrame({
    "Produto": ["Notebook", "Monitor", "Mouse", "Teclado", "Impressora"],
    "Valor": [185, 145, 120, 96, 72],
    "Faturamento": [45000, 32000, 18000, 15000, 10000]
})

# Paleta de cores para gráficos
CORES_GRAFICOS = ["#4F46E5", "#0EA5E9", "#10B981", "#F59E0B", "#8B5CF6"]

# 4. Sidebar (Menu Lateral)
with st.sidebar:
    st.markdown("## 💰 FinAI Pro")
    st.caption("Copiloto Financeiro • Minha Empresa S.A.")
    st.markdown("---")
    
    pagina = st.radio(
        "Menu",
        ["🏠 Dashboard", "📊 Análise", "📈 Previsões", "⚙️ Configurações"],
        label_visibility="visible"
    )
    
    st.markdown("---")
    st.caption("Status: 🟢 Conectado em tempo real")

# Função auxiliar para renderizar KPI Cards com cores personalizadas no topo
def render_kpi_card(titulo, valor, variacao, cor_topo="#4F46E5", positivo=True):
    badge_class = "kpi-badge-pos" if positivo else "kpi-badge-neg"
    seta = "↑" if positivo else "↓"
    html = f"""
    <div class="kpi-card" style="border-top: 4px solid {cor_topo};">
        <div class="kpi-title">{titulo}</div>
        <div class="kpi-value">{valor}</div>
        <span class="{badge_class}">{seta} {variacao}</span>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

# ==========================================
# PÁGINA 1: DASHBOARD
# ==========================================
if pagina == "🏠 Dashboard":
    st.title("🚀 Dashboard Executivo")
    st.markdown("")

    # Linha 1: 4 Cards de KPI com cores distintas no topo
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        render_kpi_card("💰 Receita", "R$ 120.000", "+18%", cor_topo="#F59E0B")
    with col2:
        render_kpi_card("📈 Lucro", "R$ 35.000", "+12%", cor_topo="#10B981")
    with col3:
        render_kpi_card("👥 Clientes", "450", "+8%", cor_topo="#6366F1")
    with col4:
        render_kpi_card("🛒 Pedidos", "1.250", "+22%", cor_topo="#0EA5E9")

    st.markdown("<br>", unsafe_allow_html=True)

    # Linha 2: Gráfico de Evolução das Vendas (Largura Total)
    with st.container(border=True):
        st.subheader("📈 Evolução das Vendas")
        fig_linha = px.area(
            df_vendas,
            x="Mês",
            y="Valor",
            markers=True,
        )
        fig_linha.update_traces(
            line_color="#4F46E5",
            line_width=3,
            fillcolor="rgba(79, 70, 229, 0.12)",
            marker=dict(size=8, color="#4F46E5", line=dict(width=2, color="#FFFFFF"))
        )
        fig_linha.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#0F172A",
            margin=dict(l=10, r=10, t=10, b=10),
            xaxis=dict(showgrid=False, title=""),
            yaxis=dict(gridcolor="#E2E8F0", title="", tickprefix="R$ "),
            height=300
        )
        st.plotly_chart(fig_linha, use_container_width=True, theme=None)

    # Linha 3: Participação por Produto & Vendas por Produto
    col_esq, col_dir = st.columns(2)

    with col_esq:
        with st.container(border=True):
            st.subheader("🥧 Participação por Produto")
            fig_pizza = px.pie(
                df_produtos,
                values="Valor",
                names="Produto",
                hole=0.45,
                color_discrete_sequence=CORES_GRAFICOS
            )
            fig_pizza.update_traces(textposition="inside", textinfo="percent+label")
            fig_pizza.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#0F172A",
                showlegend=False,
                margin=dict(l=10, r=10, t=10, b=10),
                height=300
            )
            st.plotly_chart(fig_pizza, use_container_width=True, theme=None)

    with col_dir:
        with st.container(border=True):
            st.subheader("📊 Vendas por Produto")
            fig_barras = px.bar(
                df_produtos,
                x="Produto",
                y="Valor",
                color="Produto",
                color_discrete_sequence=CORES_GRAFICOS
            )
            fig_barras.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#0F172A",
                showlegend=False,
                margin=dict(l=10, r=10, t=10, b=10),
                xaxis=dict(showgrid=False, title=""),
                yaxis=dict(gridcolor="#E2E8F0", title="Unidades"),
                height=300
            )
            st.plotly_chart(fig_barras, use_container_width=True, theme=None)

    # Linha 4: Top Produtos & Meta Mensal
    col_top, col_meta = st.columns(2)

    with col_top:
        with st.container(border=True):
            st.subheader("🏆 Top Produtos")
            st.dataframe(
                df_produtos[["Produto", "Valor", "Faturamento"]],
                use_container_width=True,
                hide_index=True
            )

    with col_meta:
        with st.container(border=True):
            st.subheader("🎯 Meta Mensal")
            st.markdown("**85%** da meta atingida (`R$ 120.000` / `R$ 141.000`)")
            st.progress(0.85)
            st.caption("Faltam R$ 21.000 para bater a meta do mês.")

# ==========================================
# PÁGINA 2: ANÁLISE
# ==========================================
elif pagina == "📊 Análise":
    st.title("📊 Análise Financeira Detalhada")
    with st.container(border=True):
        st.subheader("Receita vs. Custos Operacionais")
        fig_comp = go.Figure()
        fig_comp.add_trace(go.Bar(x=df_vendas["Mês"], y=df_vendas["Valor"], name="Receita", marker_color="#4F46E5"))
        fig_comp.add_trace(go.Bar(x=df_vendas["Mês"], y=df_vendas["Custos"], name="Custos", marker_color="#94A3B8"))
        fig_comp.update_layout(
            barmode="group",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#0F172A",
            yaxis=dict(gridcolor="#E2E8F0")
        )
        st.plotly_chart(fig_comp, use_container_width=True, theme=None)

# ==========================================
# PÁGINA 3: PREVISÕES
# ==========================================
elif pagina == "📈 Previsões":
    st.title("📈 Previsões com IA")
    with st.container(border=True):
        st.info("💡 **Insight FinAI:** Com base no crescimento atual (+18%), a receita projetada para Julho é de **R$ 154.000**.")
        meses_proj = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul (Prev)", "Ago (Prev)"]
        valores_proj = [65000, 78000, 74000, 95000, 102000, 138000, 154000, 171000]
        fig_prev = px.line(x=meses_proj, y=valores_proj, markers=True)
        fig_prev.update_traces(line_color="#10B981", line_width=3)
        fig_prev.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#0F172A",
            xaxis=dict(title=""),
            yaxis=dict(gridcolor="#E2E8F0", title="Receita Projetada (R$)")
        )
        st.plotly_chart(fig_prev, use_container_width=True, theme=None)

# ==========================================
# PÁGINA 4: CONFIGURAÇÕES
# ==========================================
elif pagina == "⚙️ Configurações":
    st.title("⚙️ Configurações do Sistema")
    with st.container(border=True):
        st.text_input("Nome da Empresa", value="Minha Empresa S.A.")
        st.number_input("Meta Mensal de Receita (R$)", value=141000, step=5000)
        if st.button("Salvar Preferências", type="primary"):
            st.success("Configurações atualizadas com sucesso!")
