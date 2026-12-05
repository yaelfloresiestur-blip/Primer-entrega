import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="Productividad de Pozos - IPR Avanzado",
    page_icon="🛢️",
    layout="wide",
)

# Estilos CSS personalizados con fuentes grandes y botones rojos
st.markdown(
    """
    <style>
    /* Tamaño general del texto más grande en toda la app */
    html, body, [class*="css"] {
        font-size: 20px !important;
    }

    /* Títulos principales más grandes */
    h1 {
        font-size: 2.8rem !important;
        font-weight: 700 !important;
        color: #FF4B4B;
    }

    /* Subtítulos y encabezados de sección */
    h2, h3 {
        font-size: 2.1rem !important;
        font-weight: 600 !important;
    }

    /* Texto de las pestañas (tabs) más grande */
    .stTabs [data-baseweb="tab"] {
        font-size: 22px !important;
        font-weight: 600 !important;
        padding: 14px 26px !important;
    }

    /* Párrafos, etiquetas y textos descriptivos */
    p, label, .stMarkdown, .stNumberInput label {
        font-size: 1.25rem !important;
    }

    /* Personalización de los botones principales (Fondo rojo, borde rojo y texto blanco) */
    .stButton > button {
        background-color: #E63946 !important;
        color: white !important;
        border: 2px solid #E63946 !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        font-size: 1.2rem !important;
        padding: 0.5rem 1rem !important;
    }

    /* Efecto al pasar el cursor sobre el botón */
    .stButton > button:hover {
        background-color: #C52233 !important;
        border: 2px solid #C52233 !important;
        color: white !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🛢️ Herramienta Avanzada de Comportamiento de Afluencia (IPR)")
st.markdown(
    """
Esta aplicación calcula y genera las curvas de afluencia (IPR) para pozos petroleros
utilizando los métodos de **Flujo Radial Estacionario**, **Vogel**, **Standing (con Eficiencia de Flujo)**,
**Jones, Blount y Glaze (JBG - Diagnóstico de Turbulencia y Daño)** y **Vogel Generalizado**, manteniendo todos los apartados visibles al mismo tiempo.

**Creadores:**
* Flores Carrillo Yael
* Salas Navarro Agueda Jaqueline
"""
)

# Creación de pestañas para mostrar todos los métodos sin menús desplegables
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "1. Flujo Estacionario",
    "2. Método de Vogel",
    "3. Método de Standing",
    "4. Método JBG",
    "5. Vogel Generalizado",
])

with tab1:
  st.header("📈 Flujo Radial en Régimen Estacionario (Yacimientos de Aceite)")
  st.markdown(
      "Calcula el gasto de aceite y el índice de productividad ($J^*$) bajo"
      " régimen estacionario ($p_e = \\text{cte}$)."
  )

  col1, col2 = st.columns(2)
  with col1:
    h = st.number_input("Espesor del yacimiento, h (ft)", value=50.0, key="h1")
    k_o = st.number_input(
        "Permeabilidad efectiva al aceite, $k_o$ (md)", value=20.0, key="ko1"
    )
    p_e = st.number_input(
        "Presión del yacimiento, $p_e$ (psia)", value=4000.0, key="pe1"
    )
    mu_o = st.number_input(
        "Viscosidad del aceite, $\\mu_o$ (cp)", value=1.5, key="mu1"
    )
    B_o = st.number_input(
        "Factor de volumen del aceite, $B_o$ (bbl/STB)", value=1.2, key="bo1"
    )
  with col2:
    r_e = st.number_input(
        "Radio de drene, $r_e$ (ft)", value=2000.0, key="re1"
    )
    r_w = st.number_input("Radio del pozo, $r_w$ (ft)", value=0.3, key="rw1")
    S = st.number_input("Factor de daño, $S$", value=0.0, key="s1")
    p_b_est = st.number_input(
        "Presión burbuja, $p_b$ (psia)",
        value=0.0,
        key="pb1",
    )

  if st.button("Calcular IPR - Flujo Estacionario", key="btn1"):
    if h <= 0:
      st.error(
          "Valor incorrecto: el espesor del yacimiento ($h$) debe ser mayor que"
          " 0. Corríjalo antes de calcular."
      )
    elif k_o <= 0:
      st.error(
          "Valor incorrecto: la permeabilidad efectiva al aceite ($k_o$) debe"
          " ser mayor que 0. Corríjalo antes de calcular."
      )
    elif p_e <= 0:
      st.error(
          "Valor incorrecto: la presión del yacimiento ($p_e$) debe ser mayor"
          " que 0. Corríjalo antes de calcular."
      )
    elif mu_o <= 0:
      st.error(
          "Valor incorrecto: la viscosidad del aceite ($\\mu_o$) debe ser"
          " mayor que 0. Corríjalo antes de calcular."
      )
    elif B_o <= 0:
      st.error(
          "Valor incorrecto: el factor de volumen del aceite ($B_o$) debe ser"
          " mayor que 0. Corríjalo antes de calcular."
      )
    elif r_w <= 0:
      st.error(
          "Valor incorrecto: el radio del pozo ($r_w$) debe ser mayor que 0."
          " Corríjalo antes de calcular."
      )
    elif r_e <= r_w:
      st.error(
          "Valor incorrecto: el radio de drene ($r_e$) debe ser mayor que el"
          " radio del pozo ($r_w$). Corríjalo antes de calcular."
      )
    elif (np.log(r_e / r_w) + S) <= 0:
      st.error(
          "Valor incorrecto: la suma $\\ln(r_e / r_w) + S$ debe ser mayor que"
          " 0 para mantener un índice de productividad positivo. Ajuste el"
          " factor de daño ($S$) o los radios."
      )
    elif p_b_est < 0 or p_b_est >= p_e:
      st.error(
          "Valor incorrecto: la presión burbuja ($p_b$) debe ser mayor o igual"
          " que 0 y menor que la presión del yacimiento ($p_e$). Corríjala"
          " antes de calcular."
      )
    else:
      denominador = 141.2 * B_o * mu_o * (np.log(r_e / r_w) + S)
      J_star = (h * k_o) / denominador
      st.success(f"**Índice de Productividad (J*):** {J_star:.4f} STB/day/psi")

      p_wf_vals = np.linspace(p_b_est, p_e, 50)
      q_o_vals = J_star * (p_e - p_wf_vals)

      x_title = "Gasto de Aceite, q_o (STB/d)"
      y_title = "Presión de Fondo Fluyente, p_wf (psia)"

      df_resultado = pd.DataFrame({
          "Gasto": q_o_vals,
          "Presión": p_wf_vals,
      })

      st.subheader("Curva IPR - Flujo Estacionario")
      chart = (
          alt.Chart(df_resultado)
          .mark_line(color="#E63946", strokeWidth=3)
          .encode(
              x=alt.X("Gasto:Q", title=x_title),
              y=alt.Y("Presión:Q", title=y_title),
          )
          .properties(height=400)
      )
      st.altair_chart(chart, use_container_width=True)

      with st.expander("Ver tabla de datos detallada"):
        df_show = pd.DataFrame({
            x_title: q_o_vals,
            y_title: p_wf_vals,
        })
        st.dataframe(df_show)

with tab2:
  st.header("📉 Método de Vogel (Yacimientos de Aceite Saturado)")
  st.markdown(
      "Calcula el comportamiento de afluencia no lineal para yacimientos"
      " saturados utilizando la correlación adimensional de Vogel."
  )

  col1, col2 = st.columns(2)
  with col1:
    p_R = st.number_input(
        "Presión media del yacimiento, p_R (psia)", value=3000.0, key="pr2"
    )
    p_wf
      
