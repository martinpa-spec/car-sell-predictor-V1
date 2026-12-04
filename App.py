from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="AutoPulse V1 | Agencia",
    page_icon="🚗",
    layout="centered",
)

RUTA_MODELO = Path(__file__).parent / "modelo_compra.joblib"


@st.cache_resource
def cargar_modelo():
    return joblib.load(RUTA_MODELO)


modelo = cargar_modelo()

EDAD_MIN, EDAD_MAX = 18, 63
SALARIO_MIN, SALARIO_MAX = 15000, 152500

st.markdown(
    """
    <style>
    body, [data-testid="stAppViewContainer"] {
        background: #090c10 !important;
        color: #f4f7fb !important;
    }
    [data-testid="stHeader"] {
        background: rgba(9, 12, 16, 0.96);
    }
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stWidgetLabel"] p,
    [data-testid="stCaptionContainer"] p {
        color: #e4eaf0 !important;
    }
    .hero {
        padding: 1.8rem 2rem;
        border-radius: 18px;
        color: white;
        background: linear-gradient(120deg, #12304a, #087e8b);
        margin: 0.5rem 0 1.5rem;
    }
    .hero .eyebrow {
        color: #bcecf0;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.12em;
    }
    .hero h1 {
        color: white;
        margin: 0.35rem 0;
    }
    .hero p {
        color: #e4f2f7;
        margin-bottom: 0;
    }
    div[data-testid="stMetric"] {
        background: #151c24;
        border: 1px solid #2c3948;
        border-radius: 14px;
        padding: 1rem;
    }
    [data-testid="stMetricLabel"],
    [data-testid="stMetricValue"] {
        color: #f4f7fb !important;
    }
    [data-testid="stNumberInput"] input {
        background: #151c24 !important;
        color: #f4f7fb !important;
        border-color: #3a4858 !important;
    }
    [data-testid="stNumberInput"] button {
        background: #202a35 !important;
        color: #f4f7fb !important;
    }
    [data-testid="stButton"] button {
        background: #087e8b;
        color: #ffffff;
        border: 0;
    }
    [data-testid="stButton"] button:hover {
        background: #0a99a5;
        color: #ffffff;
    }
    </style>
    <div class="hero">
        <div class="eyebrow">🚘 INTELIGENCIA COMERCIAL</div>
        <h1>AutoPulse V1</h1>
        <p>Conocé mejor a tus clientes. Impulsá cada oportunidad.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.subheader("Calculadora de compra 🧮")
st.write("Ingresa los datos del cliente para estimar su probabilidad de compra.")
st.caption(
    "El modelo solo se entrenó con edades de 18 a 63 años y salarios anuales "
    "de 15.000 a 152.500."
)

col_edad, col_salario = st.columns(2)
with col_edad:
    edad = st.number_input(
        "👤 Edad", min_value=EDAD_MIN, max_value=EDAD_MAX, value=35
    )
with col_salario:
    salario = st.number_input(
        "💰 Salario anual",
        min_value=SALARIO_MIN,
        max_value=SALARIO_MAX,
        value=50000,
        step=1000,
    )

if st.button("Calcular probabilidad"):
    if not EDAD_MIN <= edad <= EDAD_MAX or not SALARIO_MIN <= salario <= SALARIO_MAX:
        st.error(
            "No se puede estimar con estos valores: están fuera del rango "
            "de los datos de entrenamiento."
        )
    else:
        cliente = pd.DataFrame([{
            "Age": edad,
            "AnnualSalary": salario
        }])

        indice_compra = list(modelo.classes_).index(1)
        probabilidad = modelo.predict_proba(cliente)[0][indice_compra]

        st.metric("🚗 Probabilidad estimada de compra", f"{probabilidad:.0%}")

st.caption("✨ AutoPulse · Una estimación para apoyar, no reemplazar, el criterio del equipo.")