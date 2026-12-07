import streamlit as st
import plotly.express as px
import pandas as pd
import joblib
from pathlib import Path
from predictor import predecir_fraude

from consultas_web import (
    obtener_indicadores,
    obtener_fraudes_tipo,
    obtener_probabilidades
)
st.set_page_config(

    page_title="Fraud Intelligence",
    page_icon="️",
    layout="wide"
)

@st.cache_resource
def cargar_modelo():
    ruta = Path(__file__).parent / "random_forest.pkl"
    return joblib.load(ruta)

modelo = cargar_modelo()
st.markdown("""
<style>
[data-testid="stMetric"] {
    background-color: #162033;
    border: 1px solid #26354A;
    padding: 20px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #38BDF8;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.stTabs [data-baseweb="tab"] {
    font-size: 16px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)
st.title(" Fraud Intelligence")

df = obtener_indicadores()
df_tipo = obtener_fraudes_tipo()

tp = df["TP"].iloc[0]
tn = df["TN"].iloc[0]
fp = df["FP"].iloc[0]
fn = df["FN"].iloc[0]

precision = tp / (tp + fp)
recall = tp / (tp + fn)

costo_modelo = df["costo"].iloc[0]
costo_sin_modelo = df["fraudes"].iloc[0] * 5000

ahorro = costo_sin_modelo - costo_modelo
reduccion = ahorro / costo_sin_modelo

tab1, tab2, tab3 = st.tabs([
    "Dashboard",
    "Predictor de fraude",
    "Simulador económico"
])

with tab1:

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Transacciones", f'{df["total"].iloc[0]:,}')
    col2.metric("Fraudes detectados", f"{tp:,}")
    col3.metric("Precision", f"{precision:.2%}")
    col4.metric("Recall", f"{recall:.2%}")

    st.divider()

    col5, col6 = st.columns(2)

    with col5:

        fig = px.bar(
            df_tipo,
            x="type",
            y="fraudes",
            color="type",
            title="Fraudes por transacción"
        )

        st.plotly_chart(fig)

    with col6:

        matriz = [[tn, fp], [fn, tp]]

        fig = px.imshow(
            matriz,
            x=["Normal", "Fraude"],
            y=["Normal", "Fraude"],
            text_auto=True,
            color_continuous_scale="Blues",
            labels=dict(
                x="Predicción",
                y="Valor real"
            ),
            title="Matriz de confusión"
        )

        st.plotly_chart(fig)

    st.divider()

    st.subheader("Impacto económico simulado")

    col7, col8, col9 = st.columns(3)

    col7.metric("Costo sin modelo", f"{costo_sin_modelo:,.0f}")
    col8.metric("Costo con modelo", f"{costo_modelo:,.0f}")
    col9.metric("Reducción de costos", f"{reduccion:.2%}")

    df_costos = pd.DataFrame({
        "Escenario": ["Sin modelo", "Con modelo"],
        "Costo": [costo_sin_modelo, costo_modelo]
    })

    fig = px.bar(
        df_costos,
        x="Escenario",
        y="Costo",
        color="Escenario",
        text_auto=True,
        title="Comparación económica"
    )

    st.plotly_chart(fig)

    st.caption(
        "Resultados sobre datos sintéticos PaySim. "
        "Costos basados en supuestos de simulación."
    )

with tab2:
    st.header("Predictor de fraude")

    st.caption("Evalúa el riesgo de una nueva transacción")

    col1, col2 = st.columns(2)

    with col1:

        tipo = st.selectbox(
            "Tipo de transacción",
            ["TRANSFER", "CASH_OUT", "PAYMENT",
             "CASH_IN", "DEBIT"]
        )

        monto = st.number_input(
            "Monto de transacción",
            min_value=0.0,
            value=50000.0
        )

        step = st.number_input(
            "Hora de simulación",
            min_value=1,
            max_value=743,
            value=400
        )

    with col2:

        saldo_origen = st.number_input(
            "Saldo de origen",
            min_value=0.0,
            value=50000.0
        )

        saldo_destino = st.number_input(
            "Saldo de destino",
            min_value=0.0,
            value=0.0
        )

    if st.button("Evaluar transacción"):

        probabilidad = predecir_fraude(
            modelo,
            step,
            tipo,
            monto,
            saldo_origen,
            saldo_destino
        )

        st.divider()

        st.metric(
            "Puntuación de riesgo",
            f"{probabilidad:.2%}"
        )

        st.progress(float(probabilidad))

        if probabilidad >= 0.4:

            st.error("Transacción sospechosa")
            st.warning("Se recomienda revisión manual")

        else:

            st.success("Transacción de bajo riesgo")

        st.caption(
            "Umbral de clasificación: 40%. "
            "Modelo experimental entrenado con PaySim."
        )

with tab3:
    with tab3:

        st.header("Simulador económico")

        st.caption(
            "Evalúa el impacto financiero de distintas "
            "estrategias de detección de fraude."
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            umbral = st.slider(
                "Umbral de detección",
                min_value=0.0,
                max_value=1.0,
                value=0.4,
                step=0.01
            )

        with col2:

            costo_alerta = st.number_input(
                "Costo por revisar alerta",
                min_value=0.0,
                value=20.0
            )

        with col3:

            costo_fraude = st.number_input(
                "Costo por fraude no detectado",
                min_value=0.0,
                value=5000.0
            )

        datos = obtener_probabilidades()

        pred = datos["probabilidad_fraude"] >= umbral

        tp_sim = (
                pred & (datos["isFraud"] == 1)
        ).sum()

        fp_sim = (
                pred & (datos["isFraud"] == 0)
        ).sum()

        fn_sim = (
                ~pred & (datos["isFraud"] == 1)
        ).sum()

        tn_sim = (
                ~pred & (datos["isFraud"] == 0)
        ).sum()

        alertas = tp_sim + fp_sim

        costo_con = (
                alertas * costo_alerta
                + fn_sim * costo_fraude
        )

        costo_sin = (
                datos["isFraud"].sum() * costo_fraude
        )

        ahorro_sim = costo_sin - costo_con

        reduccion_sim = (
            ahorro_sim / costo_sin
            if costo_sin > 0 else 0
        )

        st.divider()

        col4, col5, col6, col7 = st.columns(4)

        col4.metric("Fraudes detectados", f"{tp_sim:,}")
        col5.metric("Falsas alertas", f"{fp_sim:,}")
        col6.metric("Fraudes no detectados", f"{fn_sim:,}")
        col7.metric("Alertas totales", f"{alertas:,}")

        st.subheader("Impacto financiero")

        col8, col9, col10 = st.columns(3)

        col8.metric("Costo sin modelo", f"{costo_sin:,.2f}")
        col9.metric("Costo con modelo", f"{costo_con:,.2f}")
        col10.metric("Ahorro simulado", f"{ahorro_sim:,.2f}")

        if costo_sin > 0:
            st.metric("Reducción de costos", f"{reduccion_sim:.2%}")
        else:
            st.caption("Reducción porcentual no aplicable.")

        df_simulacion = pd.DataFrame({
            "Escenario": ["Sin modelo", "Con modelo"],
            "Costo": [costo_sin, costo_con]
        })

        fig = px.bar(
            df_simulacion,
            x="Escenario",
            y="Costo",
            color="Escenario",
            text_auto=True,
            title="Comparación de costos operativos",
            color_discrete_sequence=["#ef4444", "#10b981"]
        )

        st.plotly_chart(fig)

        st.caption(
            "Simulación basada en datos sintéticos PaySim "
            "y costos hipotéticos. No representa pérdidas "
            "reales de una entidad financiera."
        )