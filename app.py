import streamlit as st

st.set_page_config(
    page_title="FinAI Pro",
    page_icon="💰",
    layout="wide"
)

st.title("💰 FinAI Pro")
st.subheader("Copiloto Financeiro com IA")

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Receita", "R$ 120.000", "18%")
col2.metric("Lucro", "R$ 35.000", "12%")
col3.metric("Clientes", "450", "8%")
col4.metric("Pedidos", "1.250", "22%")

st.success("Aplicativo funcionando!")
