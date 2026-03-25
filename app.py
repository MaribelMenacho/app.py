import streamlit as st
import pandas as pd

# Configuración de la App
st.set_page_config(page_title="Construcción Maribel", layout="wide")

# Título y Tipo de Cambio
st.title("🏗️ Gestión de Construcción - Maribel")
tipo_cambio = st.sidebar.number_input("Tipo de Cambio (1 $ a BS):", value=6.96, step=0.01)

# Conexión con tu Google Sheet (Reemplaza con tu link de CSV)
SHEET_ID = "16LQc9GbX6topAOM3UbqTNYAhqSJbUKDwWqbxbKV6sJI"
URL_PROYECTOS = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/gviz/tq?tqx=out:csv&sheet=proyecto"

# --- PANTALLA PRINCIPAL ---
tab1, tab2, tab3 = st.tabs(["📂 Proyectos", "💸 Pagos y Trámites", "🛒 Inventario"])

with tab1:
    st.header("Tus Proyectos")
    try:
        df = pd.read_csv(URL_PROYECTOS)
        for _, row in df.iterrows():
            with st.expander(f"Proyecto: {row['Descripcion']}"):
                col_img, col_data = st.columns([1, 2])
                with col_img:
                    # Si hay URL de imagen la muestra, si no una por defecto
                    foto = row['Imagen'] if pd.notnull(row['Imagen']) else "https://via.placeholder.com/300x200?text=Sin+Foto"
                    st.image(foto, use_container_width=True)
                with col_data:
                    st.write(f"**Presupuesto:** {row['Presupuesto']} $")
                    st.write(f"**Equivalente en BS:** {row['Presupuesto'] * tipo_cambio:,.2f} BS")
                    st.write(f"**Estado:** {row['Estado']}")
    except:
        st.warning("Asegúrate de que el Google Sheet tenga datos en la primera fila.")

with tab2:
    st.header("Subir Comprobante")
    st.info("Usa la cámara de tu celular para registrar pagos.")
    archivo = st.camera_input("Tomar foto al recibo")
    if archivo:
        st.success("¡Foto capturada! (Listo para guardar en Drive)")

with tab3:
    st.header("Materiales e Inventario")
    st.write("Aquí aparecerá la lista de tus compras y stock actual.")
