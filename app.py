import streamlit as st
import pandas as pd 
import numpy as np 
import yfinance as yf 
import altair as alt 
from datetime import date, timedelta

# Titulo de la aplicación
st.set_page_config(page_title="Portafolio de inversión", layout="wide")
st.title("Evolución de activos en portafolio")

# Panel Lateral
st.sidebar.header("Portafolio")

entrada_tickers = st.sidebar.text_input("Tickers",value="IVV,ILF,SOXX")

# Separar tickers ingresados 
tickers = []
for ticker in entrada_tickers:
    ticker = ticker.strip().upper()
    if ticker != "" and ticker not in tickers:
        tickers.append(ticker)

# Ingresar pesos de tickers
entrada_pesos = st.sidebar.text_input("Pesos", value="50,30,20")


# separar pesos ingresados
pesos = []
try:
    for peso in entrada_pesos.split(","):
        pesos.append(float(peso.strip()))
except ValueError:
    pesos = []
    st.sidebar.warning("Ingresa valores numericos separados por coma ejemplo: 50,30,20") 

#comentario Seleccionar rango de fechas
fecha_inicio = st.sidebar.date_input("fecha inicio", value=date(2024,1,1))
fecha_fin = st.sidebar.date_input("fecha fin", value=date.today())

descargar = st.sidebar.button("Descargar datos")
if not descargar: 
    st.info("Configura la cartera antes de descargar")
    st.stop()

#Descargar información desde Yahoo finance
datos = yf.download(tickers,start=fecha_inicio,end=fecha_fin, auto_adjust=False)
if datos.empty:
    st.warning("No hay fechas con precios disponibles")
    st.stop()    

precios = datos["Close"][tickers].dropna()
if precios.empty:
    st.warning("no hay fehcas con precios disponibles")
    st.stop()

# Calcular evolucion de cartera modelo
precios_relativos = precios / precios.iloc[0]
valores_activos = precios_relativos * pesos
valor_portafolio = valores_activos.sum(axis=1)
retorno_portafolio = (valor_portafolio/valor_portafolio.iloc[0] - 1) *100

# Grafico de precios
st.subheader("Precios de Cierre")
st.line_chart(precios)
