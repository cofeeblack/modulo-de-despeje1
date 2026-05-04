import streamlit as st

# ─────────────────────────────────────────
#  CONFIGURACIÓN DE PÁGINA
# ─────────────────────────────────────────
st.set_page_config(
    page_title="Álgebra – Despeje de y",
    page_icon="📐",
    layout="centered",
)

# ─────────────────────────────────────────
#  ESTILOS CSS PERSONALIZADOS
# ─────────────────────────────────────────
st.markdown("""
<style>
  /* Fuente y fondo */
  @import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&display=swap');

  html, body, [class*="css"] {
    font-family: 'Nunito', sans-serif;
    background-color: #F7F4EF;
  }

  /* Encabezado principal */
  .titulo-app {
    background: linear-gradient(135deg, #2E6DB4, #1A9E8F);
    color: white;
    padding: 24px 28px;
    border-radius: 16px;
    margin-bottom: 24px;
    text-align: center;
  }
  .titulo-app h1 { font-size: 1.9rem; margin: 0; font-weight: 800; }
  .titulo-app p  { font-size: 1rem; margin: 4px 0 0; opacity: 0.9; }

  /* Tarjeta de ecuación */
  .card-ecuacion {
    background: white;
    border-left: 6px solid #2E6DB4;
    border-radius: 12px;
    padding: 20px 26px;
    font-size: 2rem;
    font-weight: 800;
    color: #1B2A4A;
    text-align: center;
    margin-bottom: 20px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.07);
  }

  /* Tarjetas de pasos */
  .paso {
    background: white;
    border-radius: 14px;
    padding: 20px 24px;
    margin-bottom: 18px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06);
  }
  .paso-titulo {
    font-size: 1rem;
    font-weight: 700;
    color: #2E6DB4;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 10px;
  }

  /* Mensajes de feedback */
  .msg-ok {
    background: #E8F8F0;
    border-left: 5px solid #27AE60;
    border-radius: 10px;
    padding: 14px 18px;
    color: #1A5C36;
    font-weight: 600;
    margin-top: 10px;
  }
  .msg-error {
    background: #FEF0F0;
    border-left: 5px solid #E74C3C;
    border-radius: 10px;
    padding: 14px 18px;
    color: #7B1A1A;
    font-weight: 600;
    margin-top: 10px;
  }
  .msg-info {
    background: #EEF4FF;
    border-left: 5px solid #2E6DB4;
    border-radius: 10px;
    padding: 14px 18px;
    color: #1B3A6B;
    margin-top: 10px;
  }

  /* Tarjeta de puntos */
  .puntos-card {
    background: linear-gradient(135deg, #F39C12, #E67E22);
    border-radius: 16px;
    padding: 24px;
    text-align: center;
    color: white;
    font-size: 1.4rem;
    font-weight: 800;
    margin-top: 20px;
    box-shadow: 0 4px 16px rgba(243,156,18,0.35);
  }

  /* Resultado final */
  .resultado-final {
    background: #1A9E8F;
    color: white;
    border-radius: 14px;
    padding: 20px 28px;
    text-align: center;
    font-size: 1.7rem;
    font-weight: 800;
    margin-top: 14px;
    letter-spacing: 0.5px;
  }

  /* Botones Streamlit – tamaño grande */
  .stButton > button {
    width: 100%;
    padding: 14px 0;
    font-size: 1.05rem;
    font-weight: 700;
    border-radius: 10px;
    border: none;
    transition: all 0.2s;
  }
  .stButton > button:hover { opacity: 0.88; transform: translateY(-1px); }

  /* Ocultar menú y footer de Streamlit */
  #MainMenu, footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────
#  INICIALIZACIÓN DE ESTADO
# ─────────────────────────────────────────
def init_state():
    defaults = {
        "paso": 1,         # Paso actual (1, 2, 3 = completado)
        "puntos": 0,
        "intentos_p1": 0,
        "intentos_p2": 0,
        "completado": False,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# ─────────────────────────────────────────
#  ENCABEZADO
# ─────────────────────────────────────────
st.markdown("""
<div class="titulo-app">
  <h1>📐 Módulo 1 · Despeje de <i>y</i></h1>
  <p>Grado 10 &nbsp;·&nbsp; Ecuaciones lineales &nbsp;·&nbsp; <b>2x − 3y = 6</b></p>
</div>
""", unsafe_allow_html=True)

# Ecuación central
st.markdown('<div class="card-ecuacion">2x &minus; 3y = 6</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────
#  BARRA DE PROGRESO
# ─────────────────────────────────────────
progreso = min(st.session_state.paso - 1, 2) / 2
st.progress(progreso, text=f"Progreso: Paso {min(st.session_state.paso, 2)} de 2")

# ═══════════════════════════════════════════
#  PASO 1 – Variable dependiente
# ═══════════════════════════════════════════
with st.container():
    st.markdown('<div class="paso"><div class="paso-titulo">Paso 1 · Identificar la variable dependiente</div>', unsafe_allow_html=True)
    st.write("En la ecuación **2x − 3y = 6**, queremos despejar *y*. ¿Cuál es la **variable dependiente**?")

    opciones = ["x", "y", "Las dos", "Ninguna"]
    eleccion = st.radio(
        "Selecciona una opción:",
        opciones,
        key="radio_p1",
        index=None,
        horizontal=True,
    )

    if st.session_state.paso == 1:
        if st.button("✅ Confirmar respuesta", key="btn_p1"):
            if eleccion is None:
                st.warning("Por favor selecciona una opción antes de continuar.")
            elif eleccion == "y":
                st.markdown('<div class="msg-ok">✔ ¡Correcto! <b>y</b> es la variable dependiente: su valor depende de lo que valga x.</div>', unsafe_allow_html=True)
                st.session_state.paso = 2
                st.rerun()
            else:
                st.session_state.intentos_p1 += 1
                hint = ""
                if eleccion == "x":
                    hint = "❌ <b>x</b> es la variable <em>independiente</em>: tomamos su valor como dato de entrada. Queremos expresar <b>y</b> en función de x."
                elif eleccion == "Las dos":
                    hint = "❌ En una ecuación con dos variables, una depende de la otra. Aquí despejamos <b>y</b>, así que <b>y</b> es la dependiente."
                else:
                    hint = "❌ Sí hay variable dependiente. Queremos dejar <b>y</b> sola, así que <b>y</b> es la dependiente."
                st.markdown(f'<div class="msg-error">{hint}</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="msg-ok">✔ ¡Correcto! <b>y</b> es la variable dependiente.</div>', unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

# ═══════════════════════════════════════════
#  PASO 2 – ¿Qué operación aplicar a 2x?
# ═══════════════════════════════════════════
if st.session_state.paso >= 2:
    st.markdown('<div class="paso"><div class="paso-titulo">Paso 2 · Mover el término con x</div>', unsafe_allow_html=True)
    st.write(
        "Tenemos **2x − 3y = 6**. Para despejar *y*, necesitamos mover el término **2x** al lado derecho.\n\n"
        "Escribe **qué operación harías en ambos lados** para eliminar **2x** del lado izquierdo."
    )
    st.markdown(
        '<div class="msg-info">💡 <b>Pista:</b> La operación inversa de la suma es la resta, '
        'y viceversa. Si un término está <em>sumando</em> (o como positivo), lo eliminamos <em>restando</em> esa misma cantidad a ambos lados.</div>',
        unsafe_allow_html=True,
    )

    respuesta = st.text_input(
        "Tu respuesta (ejemplo: «restar 2x» o «sumar 2x»):",
        key="texto_p2",
        placeholder="Escribe aquí...",
    )

    CORRECTAS = {"restar 2x", "restar 2x a ambos lados", "restar 2x en ambos lados",
                 "restar 2x de ambos lados", "−2x", "-2x", "subtraer 2x"}

    ERRORES = {
        "sumar": ("❌ <b>Sumar 2x</b> no elimina el término — lo duplicaría. "
                  "Recuerda la <b>regla de operación inversa</b>: para eliminar un término que <em>suma</em>, "
                  "debes <em>restar</em> esa misma cantidad en ambos lados."),
        "dividir": ("❌ <b>Dividir entre 2x</b> no elimina el término de manera limpia en este paso. "
                    "Primero aísla el término con y restando 2x a ambos lados."),
        "multiplicar": ("❌ <b>Multiplicar</b> no elimina el término 2x. "
                        "Usa la operación inversa: como 2x está <em>sumando</em>, debes <em>restar</em> 2x a ambos lados."),
        "nada": ("❌ Algo hay que hacer. Para mover 2x, aplica la operación inversa: <em>restar 2x</em> en ambos lados."),
    }

    if st.session_state.paso == 2 and not st.session_state.completado:
        if st.button("✅ Confirmar operación", key="btn_p2"):
            r = respuesta.strip().lower()
            if not r:
                st.warning("Por favor escribe tu respuesta antes de confirmar.")
            elif r in CORRECTAS or "restar" in r and "2x" in r:
                st.session_state.completado = True
                st.session_state.puntos += 10
                st.session_state.paso = 3
                st.rerun()
            else:
                st.session_state.intentos_p2 += 1
                msg = ("❌ Eso no es correcto. Recuerda: la <b>operación inversa</b> del término positivo <b>+2x</b> "
                       "es <b>restar 2x</b> a ambos lados.")
                for clave, texto in ERRORES.items():
                    if clave in r:
                        msg = texto
                        break
                st.markdown(f'<div class="msg-error">{msg}</div>', unsafe_allow_html=True)
                st.markdown(
                    '<div class="msg-info">🔁 <b>Regla de operación inversa:</b><br>'
                    '• Si un término <em>suma</em> → resta ese mismo término a ambos lados.<br>'
                    '• Si un término <em>resta</em> → suma ese mismo término a ambos lados.</div>',
                    unsafe_allow_html=True,
                )

    elif st.session_state.completado or st.session_state.paso >= 3:
        st.markdown('<div class="msg-ok">✔ ¡Exacto! Restamos <b>2x</b> en ambos lados: <br>2x − 3y − 2x = 6 − 2x → −3y = 6 − 2x</div>', unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

# ═══════════════════════════════════════════
#  RESULTADO FINAL
# ═══════════════════════════════════════════
if st.session_state.completado or st.session_state.paso >= 3:
    st.markdown("---")
    st.markdown("### 🎯 Ecuación completamente despejada")

    pasos_html = """
    <div style="background:white;border-radius:14px;padding:22px 28px;box-shadow:0 2px 10px rgba(0,0,0,0.07);margin-bottom:16px;">
      <p style="font-size:1.05rem;color:#444;margin:6px 0;">
        <b>Paso 1.</b> Restar <b>2x</b> a ambos lados:<br>
        <span style="font-family:monospace;font-size:1.1rem;">2x − 3y − 2x = 6 − 2x</span><br>
        <span style="font-family:monospace;font-size:1.1rem;">−3y = 6 − 2x</span>
      </p>
      <p style="font-size:1.05rem;color:#444;margin:12px 0 6px;">
        <b>Paso 2.</b> Dividir todo entre <b>−3</b>:<br>
        <span style="font-family:monospace;font-size:1.1rem;">y = (6 − 2x) / (−3)</span>
      </p>
      <p style="font-size:1.05rem;color:#444;margin:6px 0;">
        <b>Simplificando:</b>
      </p>
    </div>
    """
    st.markdown(pasos_html, unsafe_allow_html=True)

    st.markdown(
        '<div class="resultado-final">y = &minus;2 + ²⁄₃ x &nbsp;&nbsp;|&nbsp;&nbsp; y = ²⁄₃ x &minus; 2</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="puntos-card">⭐ ¡Excelente trabajo! Ganaste <span style="font-size:2rem;">10 puntos</span><br>'
        f'<span style="font-size:1rem;opacity:0.9;">Puntuación total: {st.session_state.puntos} pts</span></div>',
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄 Reiniciar módulo", key="btn_reset"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()
