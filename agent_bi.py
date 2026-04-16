import streamlit as st
from claude_client import preguntar

st.set_page_config(page_title="Agente BI", page_icon="📊", layout="wide")

st.markdown("""
<style>
    .stApp { background-color: #0e1117; }
    [data-testid="stSidebar"] { background-color: #1a1d24; border-right: 1px solid #2d3139; }
    .stChatMessage { background-color: #1a1d24; border-radius: 12px; padding: 8px; margin: 4px 0; }
    .stChatInputContainer { background-color: #1a1d24; border-top: 1px solid #2d3139; }
    div[data-testid="stSidebarContent"] button {
        background-color: #2d3139 !important;
        border: 1px solid #3d4149 !important;
        color: #e0e0e0 !important;
        border-radius: 8px !important;
        font-size: 12px !important;
    }
    div[data-testid="stSidebarContent"] button:hover {
        background-color: #3d4149 !important;
        border-color: #4a90d9 !important;
    }
    h1, h2, h3 { color: #e0e0e0 !important; }
    .metric-container { background: #1a1d24; border-radius: 10px; padding: 16px; border: 1px solid #2d3139; }
</style>
""", unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    st.markdown("## 📊 Agente BI")
    st.markdown("##### AdventureWorks2019")
    st.divider()

    st.markdown("**🔍 Explorá los datos**")
    sugerencias = [
        "🏆 Top 20 productos más vendidos",
        "🏪 Top 20 tiendas por volumen",
        "🌎 Territorios con más ingresos",
        "📈 Evolución de ventas por año",
        "👥 Clientes VIP y en riesgo",
        "🎯 Análisis de ticket promedio",
        "📦 Rotación de inventario por categoría",
        "💡 Dame recomendaciones de negocio",
    ]
    for s in sugerencias:
        if st.button(s, use_container_width=True):
            st.session_state.sugerencia = s

    st.divider()
    st.markdown("**📋 Reglas de negocio activas**")
    st.markdown("""
    <div style='font-size:12px; color:#888;'>
    ✅ Rotación de inventario<br>
    ✅ Clasificación de clientes<br>
    ✅ KPIs y ticket promedio<br>
    ✅ Períodos fiscales<br>
    </div>
    """, unsafe_allow_html=True)

    st.divider()
    if st.button("🗑️ Limpiar conversación", use_container_width=True):
        st.session_state.mensajes = []
        st.rerun()

# --- Main ---
col1, col2 = st.columns([6, 1])
with col1:
    st.markdown("# 🤖 Agente BI")
    st.caption("Preguntame lo que quieras sobre ventas, productos, clientes y más.")

if "mensajes" not in st.session_state:
    st.session_state.mensajes = []

if not st.session_state.mensajes:
    st.markdown("""
    <div style='text-align:center; padding: 60px 0; color: #666;'>
        <div style='font-size: 48px;'>📊</div>
        <div style='font-size: 18px; margin-top: 12px;'>¿En qué puedo ayudarte hoy?</div>
        <div style='font-size: 14px; margin-top: 8px;'>Usá las sugerencias del panel izquierdo o escribí tu pregunta</div>
    </div>
    """, unsafe_allow_html=True)

for msg in st.session_state.mensajes:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if "sugerencia" in st.session_state:
    pregunta = st.session_state.pop("sugerencia")
else:
    pregunta = st.chat_input("Ej: ¿Cuáles son los productos más vendidos este año?")

if pregunta:
    st.session_state.mensajes.append({"role": "user", "content": pregunta})
    with st.chat_message("user"):
        st.markdown(pregunta)

    with st.chat_message("assistant"):
        with st.spinner("Analizando datos..."):
            historial = [
                {"role": m["role"], "content": m["content"]}
                for m in st.session_state.mensajes[:-1]
            ]
            respuesta = preguntar(pregunta, historial)
            st.markdown(respuesta)
            st.session_state.mensajes.append({"role": "assistant", "content": respuesta})