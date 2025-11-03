from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración de la página
st.set_page_config(page_title="EDA Vehículos - Streamlit", layout="wide")

DATA_PATH = Path(__file__).parent / "vehicles_us.csv"

@st.cache_data(show_spinner=False)
def load_data() -> pd.DataFrame:
    """Carga el dataset vehicles_us.csv desde la raíz del proyecto.
    Devuelve un DataFrame o genera una excepción si no se encuentra el archivo.
    """
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"No se encontró el archivo {DATA_PATH.name}. Asegúrate de ejecutarlo desde la raíz del proyecto "
            f"y de que el archivo exista en: {DATA_PATH}"
        )
    df = pd.read_csv(DATA_PATH)
    return df

# Encabezado
st.header("Exploración de Vehículos (Vehicles US)")
st.write(
    "Esta aplicación permite visualizar rápidamente el conjunto de datos de vehículos. "
    "Usa los selectores para elegir columnas y los botones para generar el histograma y el gráfico de dispersión."
)

# Cargar datos
try:
    car_data = load_data()
    st.write("Vista previa de los datos:")
    st.write(car_data.head())
except Exception as e:
    st.error(str(e))
    st.stop()

# ----- Controles (barra lateral) -----
st.sidebar.header("Controles")

# Columnas numéricas disponibles
numeric_cols = [c for c in car_data.columns if pd.api.types.is_numeric_dtype(car_data[c])]
numeric_cols = sorted(numeric_cols)

# Valores por defecto
default_hist_col = "odometer" if "odometer" in numeric_cols else (numeric_cols[0] if numeric_cols else None)
default_x = "odometer" if "odometer" in numeric_cols else (numeric_cols[0] if numeric_cols else None)
default_y = "price" if "price" in numeric_cols else (numeric_cols[1] if len(numeric_cols) > 1 else (numeric_cols[0] if numeric_cols else None))

# Selectores
hist_col = st.sidebar.selectbox(
    "Columna para histograma", options=numeric_cols, index=(numeric_cols.index(default_hist_col) if default_hist_col in numeric_cols else 0) if numeric_cols else None,
    disabled=not bool(numeric_cols)
)
nbins = st.sidebar.slider("Número de bins", min_value=10, max_value=120, value=50, step=5)

scatter_x = st.sidebar.selectbox(
    "Eje X (dispersión)", options=numeric_cols, index=(numeric_cols.index(default_x) if default_x in numeric_cols else 0) if numeric_cols else None,
    disabled=not bool(numeric_cols)
)
scatter_y = st.sidebar.selectbox(
    "Eje Y (dispersión)", options=numeric_cols, index=(numeric_cols.index(default_y) if default_y in numeric_cols else (1 if len(numeric_cols) > 1 else 0)) if numeric_cols else None,
    disabled=not bool(numeric_cols)
)

# Botón: Histograma (columna seleccionada)
if st.button("Mostrar histograma"):
    if not numeric_cols:
        st.error("No hay columnas numéricas disponibles para graficar.")
    elif hist_col is None:
        st.error("Selecciona una columna para el histograma.")
    else:
        fig_hist = px.histogram(
            car_data.dropna(subset=[hist_col]), x=hist_col, nbins=nbins, title=f"Distribución de {hist_col}"
        )
        fig_hist.update_layout(bargap=0.05)
        st.write(f"Histograma de {hist_col}")
        st.plotly_chart(fig_hist, use_container_width=True)

# Botón: Dispersión (columnas seleccionadas)
if st.button("Mostrar dispersión"):
    if not numeric_cols:
        st.error("No hay columnas numéricas disponibles para graficar.")
    elif scatter_x is None or scatter_y is None:
        st.error("Selecciona columnas para los ejes X e Y.")
    else:
        scatter_data = car_data.dropna(subset=[scatter_x, scatter_y]).copy()
        # Evitar valores no positivos en Y si fuese precio, aunque en general permitimos cualquier numérica
        if scatter_y == "price":
            scatter_data = scatter_data[scatter_data[scatter_y] > 0]
        fig_scatter = px.scatter(
            scatter_data,
            x=scatter_x,
            y=scatter_y,
            title=f"{scatter_y} vs {scatter_x}",
            labels={scatter_x: scatter_x.capitalize(), scatter_y: scatter_y.capitalize()},
        )
        fig_scatter.update_traces(marker=dict(size=4, opacity=0.6))
        st.write(f"Gráfico de dispersión: {scatter_y} vs {scatter_x}")
        st.plotly_chart(fig_scatter, use_container_width=True)

st.caption("Construido con Streamlit, Plotly Express y pandas.")
