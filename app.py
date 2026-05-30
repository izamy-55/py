import streamlit as st
import random

# 1. Configuración de la ventana estilo arcade
st.set_page_config(page_title="Digital Venture", page_icon="🕹️", layout="centered")

# 2. Inicializar el estado financiero del juego (Métricas de Negocios Digitales)
if "stage" not in st.session_state:
    st.session_state.stage = "Fase Semilla (Seed)"
    st.session_state.mrr = 1000        # Ingreso Mensual Recurrente inicial
    st.session_state.runway = 15000     # Caja de dinero disponible
    st.session_state.churn = 5          # % de clientes que cancelan al mes
    st.session_state.score = 0
    st.session_state.log = ["🚀 ¡Startup fundada! Capital inicial de $15,000 en caja."]
    st.session_state.game_over = False

def reiniciar_empresa():
    st.session_state.stage = "Fase Semilla (Seed)"
    st.session_state.mrr = 1000
    st.session_state.runway = 15000
    st.session_state.churn = 5
    st.session_state.score = 0
    st.session_state.log = ["🚀 Una nueva aventura digital comienza..."]
    st.session_state.game_over = False

# 3. Interfaz Visual (Estilo Tablero de Mario Bros)
st.title("🕹️ DIGITAL VENTURE: The Pixel CEO")
st.write("Toma decisiones estratégicas de negocio, escala tus ingresos y cuida tu flujo de caja.")

# Marcador clásico superior
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric(label="🍄 FASE", value=st.session_state.stage)
with col2:
    st.metric(label="💰 MRR (Suscripciones)", value=f"${st.session_state.mrr:,}")
with col3:
    st.metric(label="❤️ CAJA (Runway)", value=f"${st.session_state.runway:,}")
with col4:
    st.metric(label="👾 CHURN (Pérdida)", value=f"{st.session_state.churn}%")

st.markdown("---")

# 4. Lógica de Quiebra o Game Over
if st.session_state.runway <= 0 or st.session_state.churn >= 50:
    st.error("💥 ¡GAME OVER! Tu startup se quedó sin dinero en caja o el Churn destruyó tu base de clientes.")
    if st.button("🎮 Insert Coin (Intentar de nuevo)", on_click=reiniciar_empresa):
        st.rerun()
else:
    st.subheader("🏃‍♂️ Elige tu próximo movimiento estratégico:")
    
    col_b1, col_b2, col_b3 = st.columns(3)
    with col_b1:
        bloque_marketing = st.button("❓ Bloque Marketing (Ads)")
    with col_b2:
        bloque_producto = st.button("❓ Bloque Producto (UX)")
    with col_b3:
        bloque_bootstrap = st.button("🐢 Flujo Orgánico")

    # Costo operativo mensual simulado (Burn Rate)
    costo_operativo = int(st.session_state.mrr * 0.4)
    
    # Procesar la acción seleccionada
    if bloque_marketing:
        if random.choice([True, False]): # 50% probabilidad de éxito
            incremento = random.randint(800, 2000)
            st.session_state.mrr += incremento
            st.session_state.log.insert(0, f"🌟 ¡BOOST! Campaña viral. MRR +${incremento}.")
        else:
            pérdida = random.randint(3000, 5000)
            st.session_state.runway -= pérdida
            st.session_state.log.insert(0, f"💥 ¡Fallo! Inversión en Ads quemó ${pérdida} sin dar resultados.")
        st.session_state.runway -= costo_operativo
        st.rerun()
        
    elif bloque_producto:
        st.session_state.churn = max(2, st.session_state.churn - random.randint(1, 3))
        st.session_state.mrr += random.randint(200, 600)
        st.session_state.runway -= (2000 + costo_operativo)
        st.session_state.log.insert(0, "🛠️ ¡Mejora de Producto! El Churn baja y los usuarios son más leales.")
        st.rerun()
        
    elif bloque_bootstrap:
        st.session_state.runway += (st.session_state.mrr - costo_operativo)
        if random.random() < 0.3: # Amenaza del mercado
            st.session_state.churn += 4
            st.session_state.log.insert(0, "👾 ¡Un competidor copió tus funciones! Tu Churn sube un 4%.")
        else:
            st.session_state.log.insert(0, "🪙 Crecimiento orgánico seguro. Cobraste suscripciones con éxito.")
        st.rerun()

    # Hito de Crecimiento: Pasar a Serie A
    if st.session_state.mrr >= 8000 and st.session_state.stage == "Fase Semilla (Seed)":
        st.session_state.stage = "Serie A"
        st.session_state.runway += 50000 
        st.balloons()
        st.success("👑 ¡Felicidades! Un fondo invirtió en ti. Recibes $50,000 en caja.")

    # 5. Consola de eventos en vivo
    st.markdown("### 📝 Historial del Servidor:")
    for evento in st.session_state.log[:4]:
        st.caption(evento)
