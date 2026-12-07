import pandas as pd
import streamlit as st
from pathlib import Path

ruta = Path(__file__).parent / "datos_web"

@st.cache_data
def obtener_indicadores():
    return pd.read_csv(ruta / "indicadores.csv")


@st.cache_data
def obtener_fraudes_tipo():
    return pd.read_csv(ruta / "fraudes_tipo.csv")


@st.cache_data
def obtener_probabilidades():
    return pd.read_parquet(ruta / "probabilidades.parquet")