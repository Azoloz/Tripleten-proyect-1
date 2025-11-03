# Tripleten-proyect-1

Aplicación web simple en Streamlit para explorar el dataset `vehicles_us.csv` mediante gráficos interactivos con Plotly Express.

## ¿Qué hace esta app?

- Muestra una vista previa de los datos.
- Permite generar un histograma seleccionando la columna numérica (selector en la barra lateral).
- Permite generar un gráfico de dispersión, eligiendo columnas para los ejes X e Y (selectores en la barra lateral).

## Requisitos

- Python 3.9+
- Paquetes (ya listados en `requirements.txt`):
	- pandas
	- plotly>=5 (incluye Plotly Express)
	- streamlit

## Cómo ejecutar la app (Windows / PowerShell)

Desde la carpeta raíz del proyecto:

```powershell
# (Opcional) Instalar dependencias
pip install -r requirements.txt

# Ejecutar la app
streamlit run app.py
```

La app cargará el archivo `vehicles_us.csv` desde la raíz del proyecto.

## Estructura del proyecto

```
.
├── app.py                  # App de Streamlit
├── vehicles_us.csv         # Dataset
├── requirements.txt        # Dependencias
└── notebooks/
		└── EDA.ipynb           # Exploración en notebook
```

## Notas

- Si ejecutas la app desde otra carpeta, asegúrate de que la ruta al CSV sea correcta o lanza `streamlit run` desde la raíz del proyecto.
- La app validará que existan las columnas `odometer` y `price` para generar los gráficos correspondientes.

---

Hecho con Streamlit, Plotly Express y pandas.