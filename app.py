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
    p_wf_min = st.number_input(
        "Presión mínima de fondo fluyente evaluada, $p_{wf}$ (psia)",
        value=0.0,
        key="pwfmin1",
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
    elif p_wf_min < 0 or p_wf_min >= p_e:
      st.error(
          "Valor incorrecto: la presión mínima $p_{wf}$ debe ser mayor o igual"
          " que 0 y menor que la presión del yacimiento ($p_e$). Corríjala"
          " antes de calcular."
      )
    else:
      denominador = 141.2 * B_o * mu_o * (np.log(r_e / r_w) + S)
      J_star = (h * k_o) / denominador
      st.success(f"**Índice de Productividad (J*):** {J_star:.4f} STB/day/psi")

      p_wf_vals = np.linspace(p_wf_min, p_e, 50)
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
    p_wf_test = st.number_input(
        "Presión de fondo fluyendo de prueba, p_wf (psia)",
        value=1500.0,
        key="pwftest2",
    )
    q_test = st.number_input(
        "Gasto medido a p_wf de prueba, q_o (STB/d)", value=500.0, key="qtest2"
    )
  with col2:
    p_wf_min_vogel = st.number_input(
        "Presión mínima para la curva, p_wf (psia)",
        value=0.0,
        key="pwfmin2",
    )

  if st.button("Calcular Curva IPR de Vogel", key="btn2"):
    if p_R <= 0:
      st.error(
          "Valor incorrecto: la presión media del yacimiento ($p_R$) debe ser"
          " mayor que 0. Corríjala antes de calcular."
      )
    elif q_test <= 0:
      st.error(
          "Valor incorrecto: el gasto medido en la prueba ($q_o$) debe ser"
          " mayor que 0. Corríjalo antes de calcular."
      )
    elif p_wf_test < 0 or p_wf_test >= p_R:
      st.error(
          "Valor incorrecto: la presión de fondo fluyendo de prueba ($p_{wf}$)"
          " debe ser mayor o igual que 0 y menor que la presión del"
          " yacimiento ($p_R$). Corríjala antes de calcular."
      )
    elif p_wf_min_vogel < 0 or p_wf_min_vogel >= p_R:
      st.error(
          "Valor incorrecto: la presión mínima para la curva ($p_{wf}$) debe"
          " ser mayor o igual que 0 y menor que $p_R$. Corríjala antes de"
          " calcular."
      )
    elif p_wf_min_vogel > p_wf_test:
      st.error(
          "Valor incorrecto: la presión mínima para la curva ($p_{wf}$)"
          " no debe ser mayor que la presión de prueba ($p_{wf}$). Corríjala"
          " antes de calcular."
      )
    else:
      rel_p = p_wf_test / p_R
      frac_q = 1.0 - (0.2 * rel_p) - (0.8 * (rel_p**2))
      q_omax = q_test / frac_q
      st.success(
          f"**Gasto Máximo o Potencial (q_omax / AOF):** {q_omax:.2f} STB/day"
      )

      p_wf_vals = np.linspace(p_wf_min_vogel, p_R, 50)
      rel_p_vals = p_wf_vals / p_R
      q_o_vals = q_omax * (
          1.0 - (0.2 * rel_p_vals) - (0.8 * (rel_p_vals**2))
      )

      x_title = "Gasto de Aceite, q_o (STB/d)"
      y_title = "Presión de Fondo Fluyente, p_wf (psia)"

      df_vogel = pd.DataFrame({
          "Gasto": q_o_vals,
          "Presión": p_wf_vals,
      })

      st.subheader("Curva IPR - Método de Vogel")
      chart = (
          alt.Chart(df_vogel)
          .mark_line(color="#2A9D8F", strokeWidth=3)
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

with tab3:
  st.header("📊 Método de Standing (Considerando Daño y Eficiencia de Flujo)")
  st.markdown(
      "Extensión de Vogel que incorpora la Eficiencia de Flujo (EF)"
      " para pozos afectados por daño o estimulados."
  )

  col1, col2 = st.columns(2)
  with col1:
    p_R_std = st.number_input(
        "Presión media del yacimiento, p_R (psia)",
        value=3000.0,
        key="p_R_std",
    )
    p_wf_std = st.number_input(
        "Presión de fondo fluyendo de prueba, p_wf (psia)",
        value=1500.0,
        key="p_wf_std",
    )
    q_std = st.number_input(
        "Gasto medido a p_wf, q_o (bpd)", value=450.0, key="q_std"
    )
  with col2:
    ef = st.number_input(
        "Eficiencia de Flujo, EF",
        value=0.8,
        min_value=0.1,
        max_value=3.0,
        step=0.1,
        key="ef3",
    )
    p_wf_min_std = st.number_input(
        "Presión mínima para la curva, p_wf (psia)",
        value=0.0,
        key="p_wf_min_std",
    )

  if st.button("Calcular IPR - Standing", key="btn3"):
    term = 1.0 - (p_wf_std / p_R_std) if p_R_std != 0 else 0.0
    denom = (1.8 * ef * term) - (0.8 * (ef**2) * (term**2))
    if p_R_std <= 0:
      st.error(
          "Valor incorrecto: la presión media del yacimiento ($p_R$) debe ser"
          " mayor que 0. Corríjala antes de calcular."
      )
    elif q_std <= 0:
      st.error(
          "Valor incorrecto: el gasto medido a $p_{wf}$ ($q_o$) debe ser mayor"
          " que 0. Corríjalo antes de calcular."
      )
    elif ef <= 0:
      st.error(
          "Valor incorrecto: la eficiencia de flujo ($EF$) debe ser mayor que"
          " 0. Corríjala antes de calcular."
      )
    elif p_wf_std < 0 or p_wf_std >= p_R_std:
      st.error(
          "Valor incorrecto: la presión de prueba ($p_{wf}$) debe ser mayor o"
          " igual que 0 y menor que la presión del yacimiento ($p_R$)."
          " Corríjala antes de calcular."
      )
    elif p_wf_min_std < 0 or p_wf_min_std >= p_R_std:
      st.error(
          "Valor incorrecto: la presión mínima para la curva ($p_{wf}$) debe"
          " ser mayor o igual que 0 y menor que $p_R$. Corríjala antes de"
          " calcular."
      )
    elif p_wf_min_std > p_wf_std:
      st.error(
          "Valor incorrecto: la presión mínima para la curva ($p_{wf}$) no"
          " debe ser mayor que la presión de prueba ($p_{wf}$). Corríjala antes"
          " de calcular."
      )
    elif denom <= 0:
      st.error(
          "Valor incorrecto: los valores ingresados generan un denominador no"
          " válido en la ecuación de Standing. Corrija la eficiencia de flujo"
          " ($EF$) o las presiones."
      )
    else:
      q_omax_ef1 = q_std / denom
      if ef <= 1.0:
        q_omax_ef = q_omax_ef1 * ((1.8 * ef) - (0.8 * (ef**2)))
      else:
        q_omax_ef = q_omax_ef1 * (0.624 + (0.376 * ef))

      st.success(
          f"**Potencial sin daño (q_omax, EF=1):** {q_omax_ef1:.2f} bpd"
          f" | **Potencial con EF={ef}:** {q_omax_ef:.2f} bpd"
      )

      p_wf_vals = np.linspace(p_wf_min_std, p_R_std, 50)
      terms = 1.0 - (p_wf_vals / p_R_std)
      q_o_vals = q_omax_ef1 * (
          (1.8 * ef * terms) - (0.8 * (ef**2) * (terms**2))
      )
      q_o_vals = np.maximum(q_o_vals, 0)

      x_title = f"Gasto de Aceite, q_o (bpd) [EF={ef}]"
      y_title = "Presión de Fondo Fluyente, p_wf (psia)"

      df_std = pd.DataFrame({
          "Gasto": q_o_vals,
          "Presión": p_wf_vals,
      })

      st.subheader("Curva IPR - Método de Standing")
      chart = (
          alt.Chart(df_std)
          .mark_line(color="#E76F51", strokeWidth=3)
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

with tab4:
  st.header("⚡ Método de Jones, Blount y Glaze (JBG - Turbulencia y Daño)")
  st.markdown(
      "Permite diferenciar las caídas de presión por flujo turbulento (no"
      " darciano) y por daño mediante una prueba de multi-gasto."
  )

  p_R_jbg = st.number_input(
      "Presión media del yacimiento, p_R (psia)", value=4000.0, key="pr4"
  )
  st.markdown(
      "Ingrese los datos de la prueba de producción (multi-gasto /"
      " flow-after-flow):"
  )

  df_default = pd.DataFrame({
      "Gasto, q_o (bpd)": [300.0, 500.0, 700.0, 900.0],
      "Presión p_wf (psia)": [3750.0, 3500.0, 3180.0, 2800.0],
  })
  edited_df = st.data_editor(df_default, num_rows="dynamic", key="editor4")

  if st.button("Calcular JBG y Diagnóstico", key="btn4"):
    if p_R_jbg <= 0:
      st.error(
          "Valor incorrecto: la presión media del yacimiento ($p_R$) debe ser"
          " mayor que 0. Corríjala antes de calcular."
      )
    elif len(edited_df) < 2:
      st.error(
          "Valor incorrecto: se requieren al menos 2 filas de prueba en la"
          " tabla para aplicar el método JBG. Agregue más datos."
      )
    elif (
        edited_df["Gasto, q_o (bpd)"].isna().any()
        or edited_df["Presión p_wf (psia)"].isna().any()
    ):
      st.error(
          "Valor incorrecto: hay celdas vacías o no numéricas en la tabla de"
          " datos. Complete todos los valores antes de calcular."
      )
    else:
      q_arr = edited_df["Gasto, q_o (bpd)"].values.astype(float)
      pwf_arr = edited_df["Presión p_wf (psia)"].values.astype(float)

      if np.any(q_arr <= 0):
        st.error(
            "Valor incorrecto: todos los gastos ($q_o$) de la tabla deben ser"
            " mayores que 0. Corrija los gastos en la tabla."
        )
      elif np.any(pwf_arr < 0) or np.any(pwf_arr >= p_R_jbg):
        st.error(
            "Valor incorrecto: todas las presiones de fondo fluyendo ($p_{wf}$)"
            " deben ser mayores o iguales que 0 y menores que la presión del"
            " yacimiento ($p_R$). Corrija las presiones en la tabla."
        )
      elif len(np.unique(q_arr)) < 2:
        st.error(
            "Valor incorrecto: se necesitan al menos 2 gastos ($q_o$)"
            " diferentes para realizar el ajuste lineal. Corrija los gastos."
        )
      else:
        y_vals = (p_R_jbg - pwf_arr) / q_arr
        a, b = np.polyfit(q_arr, y_vals, 1)

        if b == 0:
          st.error(
              "Valor incorrecto: el indicador de daño ($b$) resultó igual a 0,"
              " lo que impide calcular la relación $b'/b$. Revise los datos"
              " ingresados."
          )
        else:
          if a <= 0:
            q_max = p_R_jbg / b if b > 0 else 0
          else:
            discriminant = (b**2) + (4 * a * p_R_jbg)
            q_max = (-b + np.sqrt(discriminant)) / (2 * a)

          b_prime = b + (a * q_max)
          ratio_bb = b_prime / b

          st.success(
              f"**Coeficiente de Turbulencia (a):** {a:.6f} (psi/bpd²)\n\n"
              f"**Indicador de Daño (b):** {b:.4f} (psi/bpd)\n\n"
              f"**Gasto Máximo / Potencial (q_max):** {q_max:.2f} bpd\n\n"
              f"**Parámetro b':** {b_prime:.4f} | **Relación b'/b:**"
              f" {ratio_bb:.2f}"
          )

          st.subheader("📋 Diagnóstico de la Terminación (Criterios JBG)")
          diag_msg = []
          if b <= 0.05:
            diag_msg.append(
                "✅ **Daño:** El pozo **no presenta daño** a la formación ($b"
                " \\le 0.05$)."
            )
          else:
            diag_msg.append(
                "⚠️ **Daño:** El pozo **presenta daño** a la formación ($b >"
                " 0.05$)."
            )

          if ratio_bb <= 2:
            diag_msg.append(
                "✅ **Turbulencia:** La turbulencia es baja o despreciable"
                " ($b'/b \\le 2$)."
            )
          else:
            diag_msg.append(
                "⚠️ **Turbulencia:** Existe un efecto importante de flujo"
                " turbulento/no darciano ($b'/b > 2$)."
            )

          if b <= 0.05 and ratio_bb <= 2:
            diag_msg.append(
                "🌟 **Recomendación:** La terminación del pozo es **muy"
                " buena**."
            )
          elif b <= 0.05 and ratio_bb > 2:
            diag_msg.append(
                "💡 **Recomendación:** No se recomienda estimular. La baja"
                " productividad se debe a área insuficiente del intervalo"
                " disparado. Se sugiere **incrementar el área disparada**."
            )
          elif b > 0.05 and ratio_bb <= 2:
            diag_msg.append(
                "💡 **Recomendación:** Se recomienda realizar un trabajo de"
                " **estimulación**."
            )

          for msg in diag_msg:
            st.markdown(msg)

with tab5:
  st.header("🔄 Método de Vogel Generalizado (Yacimientos Bajosaturados)")
  st.markdown(
      "Combina el comportamiento lineal (flujo monofásico arriba de $p_b$) y el"
      " comportamiento no lineal de Vogel (flujo bifásico debajo de $p_b$),"
      " detectando automáticamente si la prueba fue tomada en **Caso A** ($p_{wf}"
      " \\ge p_b$) o **Caso B** ($p_{wf} < p_b$)."
  )

  col1, col2 = st.columns(2)
  with col1:
    p_R_vg = st.number_input(
        "Presión media del yacimiento, p_R / p_ws (psia)",
        value=4000.0,
        key="pr_vg",
    )
    p_b_vg = st.number_input(
        "Presión de burbuja o saturación, p_b (psia)",
        value=2000.0,
        key="pb_vg",
    )
    p_wf_test_vg = st.number_input(
        "Presión de fondo fluyendo de prueba, p_wf (psia)",
        value=3000.0,
        key="pwftest_vg",
    )
  with col2:
    q_test_vg = st.number_input(
        "Gasto medido en la prueba, q_o (STB/d o bpd)",
        value=200.0,
        key="qtest_vg",
    )
    p_wf_eval_vg = st.number_input(
        "Evaluar gasto a una p_wf específica (psia) [Opcional]",
        value=1000.0,
        key="pwfeval_vg",
    )
    p_wf_min_vg = st.number_input(
        "Presión mínima para graficar la curva, p_wf (psia)",
        value=0.0,
        key="pwfmin_vg",
    )

  if st.button("Calcular IPR - Vogel Generalizado", key="btn5"):
    if p_R_vg <= 0:
      st.error(
          "Valor incorrecto: la presión media del yacimiento ($p_R$) debe ser"
          " mayor que 0. Corríjala antes de calcular."
      )
    elif p_b_vg <= 0:
      st.error(
          "Valor incorrecto: la presión de burbuja ($p_b$) debe ser mayor que"
          " 0. Corríjala antes de calcular."
      )
    elif p_b_vg > p_R_vg:
      st.error(
          "Valor incorrecto: la presión de burbuja ($p_b$) no puede ser mayor"
          " que la presión media del yacimiento ($p_R$) en Vogel Generalizado."
          " Corrija $p_b$ o $p_R$."
      )
    elif p_wf_test_vg < 0 or p_wf_test_vg >= p_R_vg:
      st.error(
          "Valor incorrecto: la presión de prueba ($p_{wf}$) debe ser mayor o"
          " igual que 0 y menor que la presión media del yacimiento ($p_R$)."
          " Corríjala antes de calcular."
      )
    elif q_test_vg <= 0:
      st.error(
          "Valor incorrecto: el gasto medido en la prueba ($q_o$) debe ser"
          " mayor que 0. Corríjalo antes de calcular."
      )
    elif p_wf_eval_vg < 0 or p_wf_eval_vg >= p_R_vg:
      st.error(
          "Valor incorrecto: la presión específica a evaluar ($p_{wf}$) debe"
          " ser mayor o igual que 0 y menor que $p_R$. Corríjala antes de"
          " calcular."
      )
    elif p_wf_min_vg < 0 or p_wf_min_vg >= p_R_vg:
      st.error(
          "Valor incorrecto: la presión mínima para graficar ($p_{wf}$) debe"
          " ser mayor o igual que 0 y menor que $p_R$. Corríjala antes de"
          " calcular."
      )
    else:
      if p_wf_test_vg >= p_b_vg:
        caso_str = (
            "Caso A: Prueba tomada arriba de la presión de burbuja (p_wf ≥ p_b)"
        )
        J_vg = q_test_vg / (p_R_vg - p_wf_test_vg)
        q_b_vg = J_vg * (p_R_vg - p_b_vg)
        if p_R_vg == p_b_vg:
          q_c_vg = q_test_vg / (
              1.0
              - 0.2 * (p_wf_test_vg / p_b_vg)
              - 0.8 * ((p_wf_test_vg / p_b_vg) ** 2)
          )
        else:
          q_c_vg = (q_b_vg * p_b_vg) / (1.8 * (p_R_vg - p_b_vg))
      else:
        caso_str = (
            "Caso B: Prueba tomada debajo de la presión de burbuja (p_wf < p_b)"
        )
        factor_prueba = (
            1.8 * (p_R_vg / p_b_vg)
            - 0.8
            - 0.2 * (p_wf_test_vg / p_b_vg)
            - 0.8 * ((p_wf_test_vg / p_b_vg) ** 2)
        )
        q_c_vg = q_test_vg / factor_prueba
        q_b_vg = (q_c_vg * 1.8 * (p_R_vg - p_b_vg)) / p_b_vg
        J_vg = (
            q_b_vg / (p_R_vg - p_b_vg)
            if p_R_vg != p_b_vg
            else (1.8 * q_c_vg) / p_b_vg
        )

      q_omax_vg = q_c_vg * (1.8 * (p_R_vg / p_b_vg) - 0.8)

      if p_wf_eval_vg >= p_R_vg:
        q_eval_vg = 0.0
      elif p_wf_eval_vg >= p_b_vg:
        q_eval_vg = J_vg * (p_R_vg - p_wf_eval_vg)
      else:
        q_eval_vg = q_c_vg * (
            1.8 * (p_R_vg / p_b_vg)
            - 0.8
            - 0.2 * (p_wf_eval_vg / p_b_vg)
            - 0.8 * ((p_wf_eval_vg / p_b_vg) ** 2)
        )

      st.info(f"**Condición detectada:** {caso_str}")
      st.success(
          f"**Índice de Productividad (J):** {J_vg:.4f} bpd/psi  |  "
          f"**Gasto al punto de burbuja (q_b):** {q_b_vg:.2f} bpd\n\n"
          f"**Parámetro q_c:** {q_c_vg:.2f} bpd  |  "
          f"**Potencial Máximo (q_omax):** {q_omax_vg:.2f} bpd\n\n"
          f"**Gasto evaluado a p_wf = {p_wf_eval_vg:.1f} psia:**"
          f" {q_eval_vg:.2f} bpd"
      )

      dfs_curva = []

      if p_R_vg > p_b_vg and p_wf_min_vg < p_R_vg:
        p_ini_lin = max(p_b_vg, p_wf_min_vg)
        pwf_lin = np.linspace(p_ini_lin, p_R_vg, 30)
        qo_lin = J_vg * (p_R_vg - pwf_lin)
        dfs_curva.append(
            pd.DataFrame({
                "Gasto": qo_lin,
                "Presión": pwf_lin,
                "Régimen": "Bajosaturado (Flujo Lineal, p_wf ≥ p_b)",
            })
        )

      if p_wf_min_vg < p_b_vg:
        pwf_sat = np.linspace(p_wf_min_vg, p_b_vg, 40)
        qo_sat = q_c_vg * (
            1.8 * (p_R_vg / p_b_vg)
            - 0.8
            - 0.2 * (pwf_sat / p_b_vg)
            - 0.8 * ((pwf_sat / p_b_vg) ** 2)
        )
        dfs_curva.append(
            pd.DataFrame({
                "Gasto": qo_sat,
                "Presión": pwf_sat,
                "Régimen": "Saturado (Curva Vogel, p_wf < p_b)",
            })
        )

      df_vg = pd.concat(dfs_curva, ignore_index=True)

      df_pb_point = pd.DataFrame({
          "Gasto": [q_b_vg],
          "Presión": [p_b_vg],
          "Etiqueta": [
              f"Punto de Burbuja (q_b={q_b_vg:.1f}, p_b={p_b_vg:.0f})"
          ],
      })

      x_title = "Gasto de Aceite, q_o (STB/d o bpd)"
      y_title = "Presión de Fondo Fluyente, p_wf (psia)"

      st.subheader("Curva IPR - Método de Vogel Generalizado")
      line_chart = (
          alt.Chart(df_vg)
          .mark_line(strokeWidth=3)
          .encode(
              x=alt.X("Gasto:Q", title=x_title),
              y=alt.Y("Presión:Q", title=y_title),
              color=alt.Color(
                  "Régimen:N",
                  scale=alt.Scale(
                      domain=[
                          "Bajosaturado (Flujo Lineal, p_wf ≥ p_b)",
                          "Saturado (Curva Vogel, p_wf < p_b)",
                      ],
                      range=["#3A86FF", "#E63946"],
                  ),
                  legend=alt.Legend(title="Régimen de Flujo", orient="bottom"),
              ),
          )
      )

      point_chart = (
          alt.Chart(df_pb_point)
          .mark_point(color="#FFB703", size=140, filled=True)
          .encode(
              x=alt.X("Gasto:Q"),
              y=alt.Y("Presión:Q"),
              tooltip=["Etiqueta:N"],
          )
      )

      final_chart = (line_chart + point_chart).properties(height=420)
      st.altair_chart(final_chart, use_container_width=True)

      with st.expander("Ver tabla de datos detallada"):
        pwf_tabla = np.linspace(p_wf_min_vg, p_R_vg, 25)[::-1]
        qo_tabla = np.where(
            pwf_tabla >= p_b_vg,
            J_vg * (p_R_vg - pwf_tabla),
            q_c_vg
            * (
                1.8 * (p_R_vg / p_b_vg)
                - 0.8
                - 0.2 * (pwf_tabla / p_b_vg)
                - 0.8 * ((pwf_tabla / p_b_vg) ** 2)
            ),
        )
        regimen_tabla = np.where(
            pwf_tabla >= p_b_vg,
            "Bajosaturado (Lineal)",
            "Saturado (Vogel)",
        )
        df_show_vg = pd.DataFrame({
            "Presión de Fondo Fluyente, p_wf (psia)": pwf_tabla,
            "Gasto de Aceite, q_o (bpd)": qo_tabla,
            "Régimen": regimen_tabla,
        })
        st.dataframe(df_show_vg)
