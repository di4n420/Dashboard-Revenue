from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Tracker de Pick-up · Stay U-nique",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Quitar los márgenes de Streamlit para que el dashboard use todo el ancho
st.markdown(
    """
    <style>
      .block-container {padding: 0 !important; max-width: 100% !important;}
      header[data-testid="stHeader"] {display: none;}
      footer {visibility: hidden;}
      iframe {display: block;}
      .stApp {background: #F6EFE1;}
      @media (prefers-color-scheme: dark) {.stApp {background: #111513;}}
    </style>
    """,
    unsafe_allow_html=True,
)

carpeta = Path(__file__).parent
cuerpo = (carpeta / "web" / "tracker_pickup.html").read_text(encoding="utf-8")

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
  // Ajusta la altura del marco de Streamlit al contenido, para que no haya doble scroll
  function avisarAltura() {{
    const alto = document.body.scrollHeight;
    try {{
      const marco = window.frameElement;
      marco.style.height = alto + "px";
      marco.setAttribute("height", alto);
      if (marco.parentElement) marco.parentElement.style.height = "auto";
    }} catch (e) {{
      window.parent.postMessage({{isStreamlitMessage: true, type: "streamlit:setFrameHeight", height: alto}}, "*");
    }}
  }}
  new ResizeObserver(avisarAltura).observe(document.body);
  document.addEventListener("click", () => setTimeout(avisarAltura, 60));
  window.addEventListener("load", avisarAltura);
  avisarAltura();
</script>
</body>
</html>"""

components.html(pagina, height=1800, scrolling=False)
