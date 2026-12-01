import streamlit as st 
import numpy as np
import plotly.graph_objects as go

from modelo import Polinomial, Exponencial, Trigonometrica, MonteCarlo

st.set_page_config(
    page_title="Simulador Monte Carlo",
    page_icon="📊",
    layout="wide"
)

st.title("Integración mediante Monte Carlo")
st.caption("MA2004B | Optimización Estocástica")

# PARAMETROS DE ENTRADA

st.sidebar.header("Parametros de simulacion")

tipo = st.sidebar.selectbox(
    "Tipo de funcion",
    ["Polinomial", "Exponencial", "Trigonometrica"]
)

if tipo == "Polinomial":

    st.latex(r"f(x)=\sum_{i=0}^{n}a_ix^i")

    coeficientes = st.sidebar.text_input(
        "Coeficientes (a₀, a₁, a₂, ...)", "1, 2, 3"
    )

elif tipo == "Exponencial":

    st.latex(r"f(x)=AB^x")

    A = st.sidebar.number_input("Coeficiente A", value=2.0)
    B = st.sidebar.number_input("Base B", min_value=0.0001, value=3.0)

else:

    st.latex(r"f(x)=a_1\sin(b_1x)+a_2\cos(b_2x)")

    a1 = st.sidebar.number_input("a1", value=2.0)
    b1 = st.sidebar.number_input("b1", value=1.0)
    a2 = st.sidebar.number_input("a2", value=3.0)
    b2 = st.sidebar.number_input("b2", value=2.0)

st.sidebar.header("Intervalo de integracion")

a = st.sidebar.number_input("Limite inferior", value=0.0)
b = st.sidebar.number_input("Limite superior", value=2.0)

n = st.sidebar.number_input(
    "Numero de replicas",
    min_value=1,
    max_value=1000000,
    value=10000,
    step=100
)

semilla = st.sidebar.number_input(
    "Semilla",
    min_value=0,
    value=42,
    step=1
)

# EJECUTAR SIMULACION

if st.sidebar.button("Ejecutar simulacion", type="primary"):

    try:

        if tipo == "Polinomial":
            lista = [float(c.strip()) for c in coeficientes.split(",")]
            funcion = Polinomial(lista)

        elif tipo == "Exponencial":
            funcion = Exponencial(A, B)

        else:
            funcion = Trigonometrica(a1, b1, a2, b2)

        if not np.isfinite([a, b]).all():
            raise ValueError("Los límites deben ser finitos")

        simulador = MonteCarlo(funcion, a, b, int(n), int(semilla))
        resultados = simulador.simular()

        if not np.isfinite(resultados[["Altura", "Area", "Convergencia"]]).all().all():
            raise ValueError("La funcion genera valores no finitos")

        if not np.isfinite([simulador.estimacion, simulador.exacta]).all():
            raise ValueError("La integral no es finita")

        st.session_state["simulacion"] = {
            "resultados": resultados,
            "estimacion": simulador.estimacion,
            "exacta": simulador.exacta,
            "error": simulador.error_absoluto,
            "funcion": funcion,
            "tipo": tipo,
            "a": a,
            "b": b,
            "n": int(n)
        }

    except Exception as e:
        st.session_state.pop("simulacion", None)
        st.error(str(e))

# RESULTADOS

if "simulacion" in st.session_state:

    s = st.session_state["simulacion"]

    resultados = s["resultados"]

    st.header("Resultados de la última simulación")
    st.caption("Si cambias los parámetros, vuelve a ejecutar la simulación para actualizar los resultados.")

    st.caption(
        f"Ultima simulacion: {s['tipo']} | "
        f"Intervalo [{s['a']}, {s['b']}] | "
        f"{s['n']:,} replicas"
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Integral estimada", f"{s['estimacion']:.6f}")
    c2.metric("Integral exacta", f"{s['exacta']:.6f}")
    c3.metric("Error absoluto", f"{s['error']:.6f}")

    if abs(s["exacta"]) > 1e-12:
        error_relativo = s["error"] / abs(s["exacta"]) * 100
        c4.metric("Error relativo", f"{error_relativo:.4f}%")
    else:
        c4.metric("Error relativo", "No aplica")

    area_geometrica = np.abs(resultados["Area"]).sum()

    st.caption(
        f"Area geometrica estimada: {area_geometrica:.6f}. "
        "La integral definida considera el signo de la función; el área geométrica suma las aportaciones absolutas."
    )

    tab1, tab2, tab3 = st.tabs([
        "Funcion",
        "Convergencia",
        "Datos generados"
    ])

    # GRAFICA DE LA FUNCION

    with tab1:

        x = np.linspace(s["a"], s["b"], 500)
        y = s["funcion"].evaluar(x)

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=x,
            y=y,
            mode="lines",
            fill="tozeroy",
            name="Funcion"
        ))

        muestra = resultados.head(200)

        fig.add_trace(go.Scatter(
            x=muestra["X"],
            y=muestra["Altura"],
            mode="markers",
            name="Puntos simulados"
        ))

        fig.update_layout(
            title="Funcion e intervalo de integracion",
            xaxis_title="x",
            yaxis_title="f(x)"
        )

        st.plotly_chart(fig, use_container_width=True)

    # GRAFICA DE CONVERGENCIA

    with tab2:

        indices = np.unique(np.concatenate([
            np.arange(min(1000, len(resultados))),
            np.linspace(0, len(resultados) - 1,
                        min(9000, len(resultados)), dtype=int)
        ]))

        datos = resultados.iloc[indices]

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=datos["Replica"],
            y=datos["Convergencia"],
            mode="lines",
            name="Monte Carlo"
        ))

        fig.add_hline(
            y=s["exacta"],
            line_dash="dash",
            line_color="red",
            annotation_text="Integral exacta"
        )

        fig.update_layout(
            title="Convergencia del estimador",
            xaxis_title="Numero de replicas",
            yaxis_title="Integral estimada"
        )

        fig.update_xaxes(type="log")

        st.plotly_chart(fig, use_container_width=True)

    # TABLA DE RESULTADOS

    with tab3:

        st.subheader("Resultados por replica")

        st.dataframe(
            resultados.head(1000),
            use_container_width=True
        )

        st.caption("La descarga incluye todas las replicas.")

        st.download_button(
            label="Descargar resultados CSV",
            data=resultados.to_csv(index=False),
            file_name="resultados_montecarlo.csv",
            mime="text/csv"
        )

else:

    st.info(
        "Selecciona los parametros y ejecuta la simulacion."
    )
