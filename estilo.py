"""
Diseño visual de ContaIA (colores, tipografía, botones, tarjetas y formas) y la página de Inicio.

Toma el estilo del programa «Laboratorio NIIF» (marca REDContable): rojo #c8102e, azul marino #1e3a5f,
fuente Poppins, tarjetas blancas con borde fino, botones planos y formas decorativas muy tenues.

Este archivo SOLO cambia lo visual. No toca el menú, las páginas ni los cálculos de la app.
Uso en app.py:
    import estilo
    estilo.aplicar()                      # justo después de st.set_page_config(...)
    estilo.inicio(ir, simple_listo=True)  # dentro de la página «Inicio»
"""
import streamlit as st

COLORES = {  # paleta (también sirve para los gráficos)
    "rojo": "#c8102e", "rojo_osc": "#a00c24", "azul": "#1e3a5f", "gris_azul": "#7d8a9a",
    "serie": ["#1e3a5f", "#c8102e", "#5b7ba6", "#e07a8b", "#9fb4cf", "#f2b9c2", "#4a5a6e"],
}

_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

:root{
  color-scheme:light only;
  --primario:#c8102e; --primario-osc:#a00c24; --primario-claro:#fdecee; --primario-borde:#f2b9c2;
  --azul:#1e3a5f; --azul-osc:#152a46; --azul-claro:#eaf0f7; --azul-borde:#c9d6e6;
  --texto:#1b2b40; --texto-2:#4a5a6e; --texto-3:#7d8a9a; --borde:#e1e6ed; --fondo:#f6f8fb;
  --ok:#2e7d5b; --ok-claro:#e9f5ef; --ok-borde:#b7dfc9;
  --alerta:#b06a00; --alerta-claro:#fff5e5; --alerta-borde:#f3d9ae;
  --peligro:#b3261e; --peligro-claro:#fdeeed; --peligro-borde:#f2c5bf;
  --sombra:0 1px 2px rgba(20,35,60,.05),0 6px 18px rgba(20,35,60,.05);
  --fuente:"Poppins",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
}

/* ---------------------------------------------------------------- base */
.stApp{background:var(--fondo);color:var(--texto)}
.stApp *:not([data-testid="stIconMaterial"]):not(svg):not(path):not(code):not(pre):not(.material-icons){font-family:var(--fuente)}
.stApp h1,.stApp h2,.stApp h3,.stApp h4{color:var(--azul)!important;font-weight:700;letter-spacing:-.01em}
.stApp h1{font-size:1.9rem}
.stApp h2{font-size:1.55rem}
.stApp h3{font-size:1.2rem}
.stApp p,.stApp label,.stApp li{color:var(--texto)}
.stApp [data-testid="stCaptionContainer"],.stApp [data-testid="stCaptionContainer"] p{color:var(--texto-2)}
.stApp a{color:var(--primario)}
.stApp hr{border-color:var(--borde)}
[data-testid="stHeader"]{background:transparent}
[data-testid="stMainBlockContainer"]{max-width:1260px;padding-top:2.2rem;position:relative;z-index:1}
.stApp :focus-visible{outline:3px solid var(--azul-borde)!important;outline-offset:2px}

/* ---------------------------------------------------------------- formas decorativas del fondo (rojas y casi transparentes) */
[data-testid="stMain"]::before{content:"";position:fixed;top:-80px;right:14%;width:240px;height:240px;border-radius:50%;
  border:1.5px solid var(--primario);opacity:.09;pointer-events:none;z-index:0}
[data-testid="stMain"]::after{content:"";position:fixed;bottom:7%;right:4%;width:150px;height:120px;pointer-events:none;z-index:0;opacity:.1;
  background-image:radial-gradient(var(--primario) 2.2px,transparent 2.7px);background-size:16px 16px}
[data-testid="stAppViewContainer"]::before{content:"";position:fixed;bottom:16%;right:22%;width:84px;height:84px;
  border:1.5px solid var(--primario);opacity:.08;pointer-events:none;z-index:0}
[data-testid="stAppViewContainer"]::after{content:"";position:fixed;top:30%;right:-190px;width:380px;height:380px;border-radius:50%;
  border:1.5px solid var(--primario);opacity:.07;pointer-events:none;z-index:0}
@media(max-width:959px){[data-testid="stMain"]::before,[data-testid="stMain"]::after,
  [data-testid="stAppViewContainer"]::before,[data-testid="stAppViewContainer"]::after{display:none}}

/* ---------------------------------------------------------------- menú lateral (botones de navegación, misma estructura) */
[data-testid="stSidebar"]{background:#fff;border-right:1px solid var(--borde)}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h3{font-size:1.2rem;margin-bottom:.2rem}
[data-testid="stSidebar"] [data-testid="stVerticalBlock"]{gap:.25rem}
[data-testid="stSidebar"] .stButton>button{justify-content:flex-start;text-align:left;padding:.55rem .8rem;border-radius:4px;
  border:0;border-left:3px solid transparent;background:transparent;box-shadow:none;min-height:2.5rem}
[data-testid="stSidebar"] .stButton button div,[data-testid="stSidebar"] .stButton button p{justify-content:flex-start;text-align:left!important;width:100%}
[data-testid="stSidebar"] .stButton>button *{color:var(--texto-2)!important;font-weight:500;font-size:14px}
[data-testid="stSidebar"] .stButton>button:hover{background:var(--azul-claro)}
[data-testid="stSidebar"] .stButton>button:hover *{color:var(--azul)!important}
[data-testid="stSidebar"] .stButton>button[data-testid="stBaseButton-primary"]{background:var(--primario-claro);border-left-color:var(--primario)}
[data-testid="stSidebar"] .stButton>button[data-testid="stBaseButton-primary"] *{color:var(--primario)!important;font-weight:600}
[data-testid="stSidebar"] [class*="st-key-sub_"] button{min-height:2.1rem;padding:.3rem .8rem .3rem 1.8rem}
[data-testid="stSidebar"] [class*="st-key-sub_"] button *{font-size:13px}
[data-testid="stSidebar"] [class*="__activo"] button{background:var(--primario-claro);border-left-color:var(--primario)}
[data-testid="stSidebar"] [class*="__activo"] button *{color:var(--primario)!important;font-weight:600}
[data-testid="stHeader"] button,[data-testid="stToolbar"] button{background:transparent!important;min-height:0}
[data-testid="stButtonGroup"] button{border-radius:4px!important;border:1px solid var(--azul-borde)!important;background:#fff!important;color:var(--azul)!important;font-weight:600!important}
[data-testid="stButtonGroup"] button:hover{background:var(--azul-claro)!important}
[data-testid="stButtonGroup"] button[aria-checked="true"],[data-testid="stButtonGroup"] button[aria-pressed="true"],
[data-testid="stButtonGroup"] button[kind="segmented_controlActive"]{background:var(--primario)!important;border-color:var(--primario)!important;color:#fff!important}

/* ---------------------------------------------------------------- botones */
[data-testid^="stBaseButton-primary"],[data-testid^="stBaseButton-secondary"],[data-testid="stFileUploaderDropzone"] button{border-radius:4px;font-weight:600;font-size:13.5px;
  padding:.45rem 1rem;box-shadow:none;transition:background .15s,border-color .15s,color .15s}
[data-testid^="stBaseButton-primary"]{background:var(--primario);border:1px solid var(--primario)}
[data-testid^="stBaseButton-primary"] *{color:#fff!important}
[data-testid^="stBaseButton-primary"]:hover{background:var(--primario-osc);border-color:var(--primario-osc)}
[data-testid^="stBaseButton-primary"]:disabled{background:#c3ccd7;border-color:#c3ccd7}
[data-testid^="stBaseButton-secondary"]{background:#fff;border:1px solid var(--azul-borde)}
[data-testid^="stBaseButton-secondary"] *{color:var(--azul)!important}
[data-testid^="stBaseButton-secondary"]:hover{background:var(--azul-claro);border-color:var(--azul)}
[data-testid^="stBaseButton-secondary"]:disabled{background:#fff;border-color:var(--borde)}
[data-testid^="stBaseButton-secondary"]:disabled *{color:#a7b1bd!important}

/* ---------------------------------------------------------------- siempre en modo claro (aunque el navegador esté en modo oscuro) */
html,body,.stApp{color-scheme:light only!important}
input,textarea,[data-baseweb="input"] *,[data-baseweb="base-input"] *,[data-baseweb="textarea"] *,[data-baseweb="select"] *{
  background-color:#fff!important;color:var(--texto)!important;-webkit-text-fill-color:var(--texto)}
input::placeholder,textarea::placeholder{color:var(--texto-3)!important;-webkit-text-fill-color:var(--texto-3)}
[data-baseweb="popover"] *,[data-baseweb="menu"] *,[data-baseweb="calendar"] *{background-color:#fff;color:var(--texto)}
[data-baseweb="menu"] li:hover,[data-baseweb="menu"] [aria-selected="true"],[role="option"]:hover{background-color:var(--azul-claro)!important}
[data-testid="stFileUploaderDropzone"] *{color:var(--texto-2)!important}
[data-testid="stFileUploaderDropzone"]{background:var(--azul-claro)!important}
[data-testid="stFileUploaderDropzone"] button{background:#fff!important}
[data-testid="stTooltipIcon"] svg,[data-testid="stTooltipHoverTarget"] svg{color:var(--texto-3)!important}
[data-testid="stCheckbox"] label *,[data-testid="stRadio"] label *,[data-testid="stToggle"] label *{color:var(--texto)}
[data-testid="stMetricValue"],[data-testid="stMarkdownContainer"] *{-webkit-text-fill-color:initial}
[data-testid="stCode"] pre,[data-testid="stCode"] code{background:#f1f4f8!important;color:var(--texto)!important}

/* ---------------------------------------------------------------- campos */
[data-baseweb="input"],[data-baseweb="base-input"],[data-baseweb="textarea"],[data-baseweb="select"] > div{
  background:#fff!important;border-color:var(--azul-borde)!important;border-radius:4px!important}
[data-baseweb="input"]:focus-within,[data-baseweb="textarea"]:focus-within,[data-baseweb="select"] > div:focus-within{
  border-color:var(--azul)!important;box-shadow:0 0 0 3px var(--azul-claro)}
[data-testid="stWidgetLabel"] p{font-size:13px;font-weight:500;color:var(--texto-2)}
[data-testid="stFileUploaderDropzone"]{background:var(--azul-claro);border:2px dashed var(--azul-borde);border-radius:8px}

/* ---------------------------------------------------------------- tarjetas: cifras, formularios, desplegables, tablas */
[data-testid="stMetric"]{background:#fff;border:1px solid var(--borde);border-top:3px solid var(--primario);border-radius:6px;
  box-shadow:var(--sombra);padding:14px 16px}
[data-testid="stMetricLabel"] p{color:var(--texto-2);font-size:12.5px;font-weight:500}
[data-testid="stMetricValue"]{color:var(--azul);font-weight:700}
[data-testid="stMetricValue"],[data-testid="stMetricValue"] *{font-size:1.4rem!important}
[data-testid="stForm"]{background:#fff;border:1px solid var(--borde);border-radius:6px;box-shadow:var(--sombra);padding:1.2rem 1.4rem}
[data-testid="stExpander"] details{background:#fff;border:1px solid var(--borde);border-radius:6px;box-shadow:var(--sombra)}
[data-testid="stExpander"] summary:hover{background:var(--fondo)}
[data-testid="stDataFrame"]{border:1px solid var(--borde);border-radius:6px;overflow:hidden;box-shadow:var(--sombra)}
[data-testid="stPlotlyChart"] .main-svg,[data-testid="stPlotlyChart"] .main-svg .bg{background:transparent!important;fill:transparent!important}
[data-testid="stPlotlyChart"]{background:#fff;border:1px solid var(--borde);border-radius:6px;box-shadow:var(--sombra);padding:6px 8px}
[data-testid="stVerticalBlockBorderWrapper"]{border-radius:8px}

/* ---------------------------------------------------------------- avisos */
[data-testid="stAlertContainer"]{border-radius:6px;border:1px solid var(--azul-borde);background:var(--azul-claro)}
[data-testid="stAlertContainer"] p{color:var(--texto)}
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentSuccess"]){background:var(--ok-claro);border-color:var(--ok-borde)}
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentWarning"]){background:var(--alerta-claro);border-color:var(--alerta-borde)}
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentError"]){background:var(--peligro-claro);border-color:var(--peligro-borde)}

/* ================================================================ página de Inicio */
.ci-cab{display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px;margin:.4rem 0 1.4rem}
.ci-logo{display:grid;place-items:center;width:78px;height:78px;border-radius:22px;background:var(--primario);color:#fff;
  box-shadow:0 14px 34px rgba(200,16,46,.32)}
.ci-logo svg{width:60%;height:60%;stroke:#fff;fill:none;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.stApp .ci-cab h1{font-size:clamp(34px,5vw,54px);line-height:1.05;letter-spacing:-.03em;margin:0;padding:0}
.ci-cab h1 span.rojo{color:var(--primario)}
.ci-cab h1 [data-testid="stHeaderActionElements"]{display:none}
.stApp .ci-cab h1{color:var(--azul)!important}
.ci-nota{text-align:center;font-size:12.5px;color:var(--texto-3);margin:.7rem 0 0}
.stApp .ci-lema{font-size:17px;color:var(--texto-2);max-width:660px;margin:0}
.ci-eleccion{text-align:center;font-size:13px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--texto-3);margin:.2rem 0 1rem}

/* las dos cajas con la misma altura y el botón al fondo */
[data-testid="stHorizontalBlock"]:has(.ci-marca){align-items:stretch!important}
[data-testid="stColumn"]:has(.ci-marca){display:flex}
[data-testid="stColumn"]:has(.ci-marca) > [data-testid="stVerticalBlock"]{flex:1;height:100%}
[data-testid="stColumn"]:has(.ci-marca) [data-testid="stLayoutWrapper"]:has(.ci-marca){flex:1;height:100%}
[data-testid="stColumn"]:has(.ci-marca) [data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .ci-marca){flex:1;height:100%}
/* cada caja = contenedor con borde que lleva la marca .ci-marca */
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .ci-marca){background:#fff;border:1px solid var(--borde);border-radius:14px;
  box-shadow:var(--sombra);padding:.5rem .6rem;display:flex;flex-direction:column}
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .ci-marca) [data-testid="stElementContainer"]:has([data-testid="stButton"]){display:flex;justify-content:flex-start;margin-top:auto}
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .ci-marca) [data-testid="stButton"]{width:auto}
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .ci-marca) [data-testid^="stBaseButton"]{border-radius:999px;padding:.7rem 2.2rem;font-size:15.5px;
  box-shadow:0 10px 24px rgba(200,16,46,.28)}
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .ci-marca) [data-testid^="stBaseButton"]:disabled{box-shadow:none}

.ci-top{display:flex;align-items:center;gap:14px}
.ci-num{display:grid;place-items:center;flex:none;width:30px;height:30px;border-radius:50%;background:var(--azul);color:#fff;font-weight:700;font-size:14px}
.ci-dest .ci-num,.ci-num.r{background:var(--primario)}
.ci-ico{display:grid;place-items:center;flex:none;width:52px;height:52px;border-radius:50%;background:var(--azul-claro);color:var(--azul)}
.ci-ico.r{background:var(--primario-claro);color:var(--primario)}
.ci-ico svg{width:50%;height:50%;stroke:currentColor;fill:none;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.ci-tit{flex:1;min-width:0}
.ci-tit small{display:block;font-size:11.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--primario)}
.stApp .ci-tit h2{font-size:21px;margin:0;padding:0;line-height:1.2}
.ci-pronto{display:inline-flex;align-items:center;padding:2px 10px;border-radius:999px;font-size:11.5px;font-weight:600;
  background:var(--alerta-claro);color:var(--alerta);border:1px solid var(--alerta-borde);white-space:nowrap}
.stApp .ci-desc{font-size:14px;color:var(--texto-2);line-height:1.5;margin:.7rem 0 .8rem}

/* muestra visual: cómo se ve el recorrido */
.ci-muestra{display:grid;grid-template-columns:minmax(0,1fr) 26px minmax(0,1fr);align-items:center;gap:6px;padding:12px;border-radius:10px;
  background:var(--fondo);border:1px dashed var(--borde)}
.ci-flecha{display:grid;place-items:center;color:var(--primario)}
.ci-flecha svg{width:22px;height:22px;stroke:currentColor;fill:none;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.ci-mini{background:#fff;border:1px solid var(--borde);border-radius:8px;padding:9px 10px;display:flex;flex-direction:column;gap:6px;min-height:132px}
.ci-etq{font-size:10.5px;font-weight:700;color:var(--primario);letter-spacing:.03em;text-transform:uppercase}
.ci-chips{display:flex;flex-wrap:wrap;gap:4px}
.ci-chips i{font-style:normal;font-size:10.5px;font-weight:600;padding:2px 8px;border-radius:999px;background:var(--fondo);border:1px solid var(--borde);color:var(--texto-2)}
.ci-chips i.on{background:var(--primario-claro);border-color:var(--primario-borde);color:var(--primario)}
.ci-campo{display:flex;align-items:center;gap:6px}
.ci-campo b{flex:none;width:34%;height:6px;border-radius:3px;background:var(--azul)}
.ci-campo span{flex:1;height:14px;border-radius:3px;background:var(--fondo);border:1px solid var(--borde)}
.ci-doc{display:flex;gap:8px;align-items:center}
.ci-doc em{font-style:normal;display:grid;place-items:center;flex:none;width:30px;height:38px;border-radius:3px;background:var(--azul-claro);border:1px solid var(--azul-borde);
  color:var(--azul);font-size:8.5px;font-weight:700}
.ci-lineas{display:flex;flex-direction:column;gap:5px;flex:1}
.ci-lineas b,.ci-lineas span{display:block;height:6px;border-radius:3px;background:#d6dde6}
.ci-lineas b{background:var(--azul);width:60%}
.ci-lineas span.c{width:65%}
.ci-lee{display:inline-flex;align-items:center;gap:5px;align-self:flex-start;font-size:10.5px;font-weight:600;color:var(--primario);
  background:var(--primario-claro);border:1px solid var(--primario-borde);border-radius:999px;padding:2px 9px}
.ci-lee svg{width:12px;height:12px;stroke:currentColor;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.ci-fila{display:grid;grid-template-columns:1fr 34px 34px;gap:4px;font-size:10px;color:var(--texto-2);align-items:center;
  padding-bottom:3px;border-bottom:1px solid var(--borde)}
.ci-fila.h{font-weight:700;color:var(--azul);font-size:9.5px}
.ci-fila u{text-decoration:none;text-align:right;font-variant-numeric:tabular-nums;color:var(--texto)}
.ci-ok{display:inline-flex;align-items:center;gap:4px;font-size:10.5px;font-weight:600;color:var(--ok);margin-top:auto}
.ci-ok svg{width:12px;height:12px;stroke:currentColor;fill:none;stroke-width:2.8;stroke-linecap:round;stroke-linejoin:round}

.ci-pasos{list-style:none;margin:.9rem 0 1.1rem;padding:0;display:flex;flex-direction:column;gap:8px}
.stApp .ci-pasos li{display:flex;gap:10px;align-items:flex-start;font-size:13.5px;line-height:1.4;color:var(--texto)}
.ci-pasos li b{flex:none;display:grid;place-items:center;width:22px;height:22px;border-radius:50%;background:var(--azul-claro);color:var(--azul);font-size:12px;font-weight:700}
.ci-dest .ci-pasos li b{background:var(--primario-claro);color:var(--primario)}

/* reportes que comparten las dos versiones */
.ci-comun{margin:1.2rem auto 0;max-width:1060px;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:8px 8px;
  padding:12px 16px;background:#fff;border:1px solid var(--borde);border-radius:10px;box-shadow:var(--sombra)}
.ci-comun strong{font-size:13px;color:var(--azul);margin-right:6px}
.ci-comun i{font-style:normal;display:inline-flex;align-items:center;gap:5px;padding:3px 11px;border-radius:999px;background:var(--fondo);
  border:1px solid var(--borde);font-size:12px;font-weight:600;color:var(--azul)}

@media(max-width:959px){.ci-muestra{grid-template-columns:1fr}.ci-flecha{transform:rotate(90deg)}}
"""

_I = {  # íconos de línea
    "logo": '<path d="M4 19.5V5a2 2 0 0 1 2-2h14v16H6a2 2 0 0 0-2 2.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20"/><path d="M9 8h7M9 12h5"/>',
    "lapiz": '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
    "factura": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M9 13h6M9 17h4"/>',
    "chispa": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M18 6l-2.5 2.5M8.5 15.5 6 18"/>',
    "flecha": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
}


def _plano(h):
    """Quita saltos y sangrías: el parser de Markdown rompería el HTML con líneas indentadas."""
    return "".join(l.strip() for l in h.splitlines())


def _svg(nombre):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{_I[nombre]}</svg>'


def aplicar():
    """Inyecta el diseño. Llamar una vez por ejecución, justo después de st.set_page_config."""
    st.markdown(f"<style>{_CSS}</style>", unsafe_allow_html=True)


def _asiento(titulo="Asiento"):
    return f"""<div class="ci-mini"><span class="ci-etq">{titulo}</span>
      <div class="ci-fila h"><span>Cuenta</span><u>Debe</u><u>Haber</u></div>
      <div class="ci-fila"><span>Por cobrar / caja</span><u>1,180</u><u></u></div>
      <div class="ci-fila"><span>Impuesto</span><u></u><u>180</u></div>
      <div class="ci-fila"><span>Ventas</span><u></u><u>1,000</u></div>
      <span class="ci-ok">{_svg("check")}Debe = Haber</span></div>"""


def _caja_simple(listo=True):
    pronto = ""
    return f"""<div class="ci-marca"></div>
    <div class="ci-top"><span class="ci-num">1</span><span class="ci-ico">{_svg("lapiz")}</span>
      <div class="ci-tit"><small>Primera forma</small><h2>Modo simple</h2></div>{pronto}</div>
    <p class="ci-desc">Sin subir archivos. Tú registras cada operación llenando sus datos: documento, moneda, monto e impuesto. La app arma el asiento.</p>
    <div class="ci-muestra" aria-hidden="true">
      <div class="ci-mini"><span class="ci-etq">Tipo de operación</span>
        <div class="ci-chips"><i class="on">Venta</i><i>Compra</i><i>Gasto</i><i>Honorarios</i></div>
        <span class="ci-etq">Datos</span>
        <div class="ci-campo"><b></b><span></span></div><div class="ci-campo"><b></b><span></span></div><div class="ci-campo"><b></b><span></span></div></div>
      <span class="ci-flecha">{_svg("flecha")}</span>
      {_asiento()}
    </div>
    <ol class="ci-pasos">
      <li><b>1</b><span>Elige la operación: venta, compra, gasto, planilla y más.</span></li>
      <li><b>2</b><span>Llena los datos: documento, moneda, monto e impuesto.</span></li>
      <li><b>3</b><span>La app arma el asiento y tú lo registras.</span></li>
    </ol>"""


def _caja_lector():
    return f"""<div class="ci-marca ci-dest"></div>
    <div class="ci-top"><span class="ci-num">2</span><span class="ci-ico r">{_svg("factura")}</span>
      <div class="ci-tit"><small>Segunda forma</small><h2>Lector de facturas</h2></div></div>
    <p class="ci-desc">Subes la factura y la IA la lee por ti: identifica el tipo de documento, los importes y propone el asiento.</p>
    <div class="ci-muestra" aria-hidden="true">
      <div class="ci-mini"><span class="ci-etq">Documento</span>
        <div class="ci-doc"><em>PDF</em><div class="ci-lineas"><b></b><span></span><span class="c"></span></div></div>
        <span class="ci-lee">{_svg("chispa")}La IA lee el documento</span>
        <div class="ci-lineas"><span></span><span class="c"></span></div></div>
      <span class="ci-flecha">{_svg("flecha")}</span>
      {_asiento("Asiento propuesto")}
    </div>
    <ol class="ci-pasos">
      <li><b>1</b><span>Sube facturas, boletas, recibos o vouchers (PDF o imagen).</span></li>
      <li><b>2</b><span>La IA lee cada documento y propone el asiento.</span></li>
      <li><b>3</b><span>Revisas, corriges si hace falta y registras.</span></li>
    </ol>"""


def inicio(elegir):
    """Página de Inicio con las dos cajas. `elegir("simple" | "lector")` guarda la elección y sigue con el alta."""
    st.markdown(_plano(f"""<div class="ci-cab"><span class="ci-logo">{_svg("logo")}</span>
      <h1>Laboratorio <span class="rojo">Contable</span></h1>
      <p class="ci-lema">Contabilidad automática con IA. Elige cómo quieres registrar tus operaciones.</p></div>
      <p class="ci-eleccion">Dos formas de trabajar</p>"""), unsafe_allow_html=True)
    c1, c2 = st.columns(2, gap="large")
    with c1, st.container(border=True):
        st.markdown(_plano(_caja_simple(True)), unsafe_allow_html=True)
        st.button("Usar el modo simple →", key="modo_simple", type="primary", on_click=elegir, args=("simple",))
    with c2, st.container(border=True):
        st.markdown(_plano(_caja_lector()), unsafe_allow_html=True)
        st.button("Usar el lector de facturas →", key="modo_lector", type="primary", on_click=elegir, args=("lector",))
    st.markdown(_plano("""<div class="ci-comun"><strong>Los dos modos usan los mismos reportes:</strong>
      <i>Libro Diario</i><i>Registro de Compras</i><i>Registro de Ventas</i><i>Impuestos</i><i>Estados financieros</i></div>"""), unsafe_allow_html=True)
