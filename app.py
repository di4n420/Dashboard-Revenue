import json
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Revenue Dashboard · Stay U-nique",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Quitar los márgenes de Streamlit para que el dashboard use toda la pantalla
st.markdown(
    """
    <style>
      .block-container {padding: 0 !important; max-width: 100% !important;}
      header[data-testid="stHeader"] {display: none;}
      footer {visibility: hidden;}
      iframe {display: block;}
      [data-testid="stVerticalBlock"] {gap: 0 !important;}
      html, body, .stApp, [data-testid="stMain"], [data-testid="stAppViewContainer"] {overflow: hidden !important;}
      .stApp {background: #F6EFE1;}
      @media (prefers-color-scheme: dark) {.stApp {background: #111513;}}
    </style>
    """,
    unsafe_allow_html=True,
)

carpeta = Path(__file__).parent
cuerpo = (carpeta / "web" / "dashboard.html").read_text(encoding="utf-8")

# La calculadora de paridad se guarda aparte y se inserta en Channel Distribution
calculadora = (carpeta / "web" / "calculadora_paridad.html").read_text(encoding="utf-8")
cuerpo = cuerpo.replace("/*CALC_JSON*/null", json.dumps(calculadora).replace("</", "<\\/"))

# El HTML del dashboard no trae <head> propio: se envuelve aquí con la misma base mínima
pagina = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  body {{margin: 0; font-size: 14px; font-family: system-ui, -apple-system, "Segoe UI", sans-serif;}}
  img {{max-width: 100%;}}
  [hidden] {{display: none !important;}}
</style>
</head>
<body>
{cuerpo}
<script>
  // El marco ocupa exactamente la pantalla: así la barra lateral queda fija y solo hay un scroll
  function ajustarMarco() {{
    try {{
      const marco = window.frameElement;
      const alto = window.parent.innerHeight;
      marco.style.height = alto + "px";
      marco.setAttribute("height", alto);
      if (marco.parentElement) marco.parentElement.style.height = alto + "px";
    }} catch (e) {{
      window.parent.postMessage({{isStreamlitMessage: true, type: "streamlit:setFrameHeight", height: 900}}, "*");
    }}
  }}
  try {{ window.parent.addEventListener("resize", ajustarMarco); }} catch (e) {{}}
  window.addEventListener("load", ajustarMarco);
  ajustarMarco();
</script>
</body>
</html>"""

components.html(pagina, height=900, scrolling=True)
