import pandas as pd
import os
import streamlit as st

PATH =""

meses = [
    ("01", "Enero"), ("02", "Febrero"), ("03", "Marzo"),
    ("04", "Abril"), ("05", "Mayo"), ("06", "Junio"),
    ("07", "Julio"), ("08", "Agosto"), ("09", "Septiembre"),
    ("10", "Octubre"), ("11", "Noviembre"), ("12", "Diciembre")
]

@st.cache_resource      # Cambiamos a este decorador ya que creamos las copias del df original
def cargar_datos():
    ruta = "data/importaciones_2025.parquet"
    df = pd.read_parquet(ruta)
    return df

#barra lateral (menu)
def generarMenu():
    with st.sidebar:
        #creamos dos columnas
        col_1, col_2 = st.columns([1, 6])
        with col_1:
            #temporal
            st.write("🗺️")
        with col_2:
            st.markdown("<h3 style='white-space: nowrap; margin-top: 5px; padding-top: 0px;'>IMPORTACIONES TECH</h3>", unsafe_allow_html=True)
            
            st.page_link(
            page="app.py",
            label="Inicio",
            icon="📝"
            ) 
            st.page_link(
            page="pages/1_TOP_10.py",
            label="TOP 10",
            icon="🔝"
            ) 
            st.page_link(
            page="pages/3_Paises_origen.py",
            label="Paises de origen",
            icon="🌍"
            ) 
            st.page_link(
            page="pages/categorias.py",         #page="pages\categorias.py" STREAMLIT NO RECONOCE \
            label="Productos principales",
            icon="📊"
            ) 
            st.page_link(
            page="pages/prediccion.py",         #page="pages\prediccion.py", STREAMLIT NO RECONOCE \
            label="Predicciones 2026",
            icon="📉"
            ) 

# SATURAS LA MEMORIA, PARA ESO LA FUNCIÓN
#df = cargar_datos()

