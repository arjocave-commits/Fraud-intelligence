# Fraud Intelligence

[![Live App](https://img.shields.io/badge/Streamlit-Live_App-red)](https://fraud-intelligence-nk9e4qssqn8bl5m3paifrm.streamlit.app)

## Demo interactiva

[Acceder a Fraud Intelligence](https://fraud-intelligence-nk9e4qssqn8bl5m3paifrm.streamlit.app)

Explora los indicadores financieros, evalúa nuevas
transacciones y simula diferentes estrategias de
detección de fraude.

Sistema de detección de fraude financiero mediante
Machine Learning, análisis de datos y simulación económica.

## Objetivo de negocio

Identificar transacciones potencialmente fraudulentas,
reducir pérdidas económicas y predecir fraudes.

## Dataset

- Fuente: PaySim (datos sintéticos).
- Transacciones: 6,362,620.
- Fraudes: 8,213.
- Tasa de fraude: 0.1291%.

## Tecnologías

- Python y Pandas
- SQL Server
- Scikit-learn
- Streamlit y Plotly
- Git y GitHub

## Metodología

1. Análisis exploratorio de datos.
2. Limpieza y transformación.
3. Ingeniería de características.
4. División temporal de entrenamiento, validación y prueba.
5. Entrenamiento de Random Forest.
6. Evaluación de métricas de clasificación.
7. Simulación de costos operativos.
8. Desarrollo de una aplicación interactiva.

## Resultados del modelo

| Métrica | Resultado |
|---|---:|
| Precision | 99.98% |
| Recall | 99.67% |
| F1-score | 99.82% |
| Verdaderos positivos | 4,244 |
| Falsos positivos | 1 |
| Falsos negativos | 14 |

Resultados obtenidos sobre el conjunto de prueba
con un umbral de clasificación de 0.40.

## Impacto económico simulado

- Costo sin detección: S/ 21,290,000.
- Costo con detección: S/ 154,900.
- Ahorro potencial: S/ 21,135,100.
- Reducción de costos: 99.27%.

Los costos corresponden a supuestos de simulación,
no a ahorros financieros reales.

## Aplicación interactiva

La aplicación cuenta con tres módulos:

- Dashboard de indicadores financieros.
- Predictor de riesgo de fraude.
- Simulador económico con umbral ajustable.

## Arquitectura

Python procesa los datos y entrena el modelo.
SQL Server almacena los resultados del análisis.
Streamlit consume datos previamente exportados
y utiliza el modelo entrenado para realizar predicciones.

## Ejecución local

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Limitaciones

El dataset es sintético y presenta patrones que
quizás pueden facilitar la clasificación del fraude.

## Estructura del repositorio

- app.py: interfaz principal de Streamlit.
- predictor.py: procesamiento y predicción de transacciones.
- consultas_web.py: acceso a los datos exportados.
- datos_web/: indicadores y resultados del modelo.
- random_forest.pkl: modelo entrenado.
- requirements.txt: dependencias del proyecto.
- .streamlit/: configuración visual de la aplicación.

## Validación del modelo

| Conjunto | Transacciones | Fraudes |
|---|---:|---:|
| Entrenamiento | 3,792,821 | 3,175 |
| Validación | 1,276,276 | 780 |
| Prueba | 1,293,523 | 4,258 |

Se utilizó una división temporal para respetar
el orden cronológico de las transacciones.

## Autor

Jorge Capcha Vertiz

Estudiante de Ingeniería Industrial - UNMSM.
Enfoque en Data Analytics, Machine Learning y Automatización.