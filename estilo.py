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
import time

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

/* ---------------------------------------------------------------- tamaño general: la app se ve como con el navegador al 90 % */
html:not(:has(.ci-cab)){zoom:.9}
html:not(:has(.ci-cab)) [data-testid="stAppViewContainer"],html:not(:has(.ci-cab)) [data-testid="stMain"],html:not(:has(.ci-cab)) [data-testid="stSidebar"]{height:calc(100vh / .9)}

/* las tablas (canvas) se quedan a su escala real para verse nítidas y a todo el ancho */
html:not(:has(.ci-cab)) [data-testid="stDataFrame"]{zoom:1.1111}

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
[data-testid="stButtonGroup"] button[kind="segmented_controlActive"]{background:#d9e8f7!important;border-color:#a9c6e6!important;color:#111!important}
[data-testid="stButtonGroup"] button[aria-checked="true"] *,[data-testid="stButtonGroup"] button[aria-pressed="true"] *,
[data-testid="stButtonGroup"] button[kind="segmented_controlActive"] *{color:#111!important}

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

/* ---------------------------------------------------------------- observaciones: botón amarillo desplegable */
[class*="st-key-obs_"] [data-testid="stExpander"] details{background:var(--alerta-claro);border:1px solid var(--alerta-borde);border-radius:6px;box-shadow:none}
[class*="st-key-obs_"] [data-testid="stExpander"] summary{padding:.45rem .9rem;font-weight:600}
[class*="st-key-obs_"] [data-testid="stExpander"] summary *{color:var(--alerta)!important;font-size:13.5px}
[class*="st-key-obs_"] [data-testid="stExpander"] summary:hover{background:#ffeccc}
[class*="st-key-obs_"] [data-testid="stExpander"] details[open] summary{border-bottom:1px solid var(--alerta-borde)}
[class*="st-key-obs_"] [data-testid="stExpander"] li,[class*="st-key-obs_"] [data-testid="stExpander"] p{font-size:13.5px;color:var(--texto)}
[class*="st-key-obs_"] [data-testid="stExpander"] ul{margin:.2rem 0;padding-left:1.2rem}

/* ---------------------------------------------------------------- avisos */
[data-testid="stAlertContainer"]{border-radius:6px;border:1px solid var(--azul-borde);background:var(--azul-claro)}
[data-testid="stAlertContainer"] p{color:var(--texto)}
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentSuccess"]){background:var(--ok-claro);border-color:var(--ok-borde)}
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentWarning"]){background:var(--alerta-claro);border-color:var(--alerta-borde)}
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentError"]){background:var(--peligro-claro);border-color:var(--peligro-borde)}

/* el componente invisible de cookies no debe ocupar espacio (evita saltos al cambiar de página) */
[data-testid="stElementContainer"]:has(iframe[title*="cookie_controller"]){position:absolute;width:0;height:0;overflow:hidden;margin:0}

/* ================================================================ página de Inicio (menú + vista previa) */
.ci-cab{display:flex;align-items:center;gap:16px;margin:0 0 1rem}
.ci-logo{display:grid;place-items:center;flex:none;width:56px;height:56px;border-radius:15px;background:var(--primario);color:#fff;box-shadow:0 10px 24px rgba(200,16,46,.28)}
.ci-logo svg{width:58%;height:58%;stroke:#fff;fill:none;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.stApp .ci-cab h1{font-size:clamp(30px,3.2vw,44px);line-height:1.1;letter-spacing:-.03em;margin:0;padding:0;color:var(--azul)!important;white-space:nowrap}
.ci-cab h1 span.rojo{color:var(--primario)}
.ci-cab h1 [data-testid="stHeaderActionElements"]{display:none}
.stApp .ci-lema{font-size:13.5px;color:var(--texto-2);margin:0 0 1.6rem;max-width:520px;line-height:1.6}
.ci-eleccion{font-size:13px;font-weight:600;letter-spacing:.03em;text-transform:uppercase;color:var(--azul);margin:0 0 .9rem}

[data-testid="stMainBlockContainer"]:has(.ci-cab){max-width:1560px;padding:2.8rem 2.5rem .6rem}
/* más aire entre las tarjetas de la izquierda */
[data-testid="stColumn"]:has(.ci-cab) > [data-testid="stVerticalBlock"]{gap:1.1rem}
/* tarjetas del menú (izquierda) */
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .ci-marca){background:#fff;border:1px solid var(--borde);border-radius:12px;
  box-shadow:var(--sombra);padding:1.2rem 1.4rem;gap:.55rem}
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .ci-marca.ci-act){border-color:var(--azul-borde);box-shadow:0 0 0 3px var(--azul-claro),var(--sombra)}
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .ci-marca) [data-testid="stHorizontalBlock"]{gap:.5rem;flex-wrap:wrap}
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .ci-marca) [data-testid="stColumn"]{min-width:0;flex:0 0 auto;width:auto!important}
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .ci-marca) [data-testid^="stBaseButton"]{padding:.25rem .9rem;min-height:2.1rem;font-size:12.5px;border-radius:6px;white-space:nowrap}
[data-testid="stBaseButton-tertiary"]{background:transparent;border:0;box-shadow:none}
[data-testid="stBaseButton-tertiary"] *{color:var(--primario)!important;font-weight:600;font-size:13px}
[data-testid="stBaseButton-tertiary"]:hover{background:var(--primario-claro)}

.ci-top{display:flex;align-items:center;gap:14px;margin-bottom:.1rem}
.ci-num{display:grid;place-items:center;flex:none;width:26px;height:26px;border-radius:50%;background:var(--azul);color:#fff;font-weight:700;font-size:12.5px}
.ci-ico{display:grid;place-items:center;flex:none;width:44px;height:44px;border-radius:50%;background:var(--azul-claro);color:var(--azul)}
.ci-ico.r{background:var(--primario-claro);color:var(--primario)}
.ci-ico svg{width:50%;height:50%;stroke:currentColor;fill:none;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.ci-tit{flex:1;min-width:0}
.ci-tit small{display:block;font-size:10.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--primario)}
.stApp .ci-tit h2{font-size:20px;margin:0;padding:0;line-height:1.2}
.stApp .ci-desc{font-size:12.5px;color:var(--texto-2);line-height:1.55;margin:.5rem 0 1rem!important}
.ci-adicional{font-size:12.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--azul);margin:1rem 0 .6rem}

/* panel de vista previa (derecha) */
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .ci-panelm){background:linear-gradient(180deg,#fff,#f7f9fc);border:1px solid var(--borde);border-radius:22px;
  box-shadow:0 10px 40px rgba(20,35,60,.08);padding:1.4rem 1.5rem;gap:1rem;height:clamp(500px,calc(100vh - 6rem),720px)!important;min-height:clamp(500px,calc(100vh - 6rem),720px)!important;flex:none!important;box-sizing:border-box;overflow:hidden}
.ci-eyebrow{font-size:13px;color:var(--texto-2);margin:0}
.stApp .ci-ptit{font-size:28px;margin:0 0 1rem;line-height:1.25;padding:0;letter-spacing:-.02em}
[class*="st-key-pv_"] button{padding:.25rem .8rem;min-height:2rem;font-size:12.5px;border-radius:6px;white-space:nowrap}
[class*="st-key-pv_"]{width:auto!important}
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .ci-panelm) [data-testid="stHorizontalBlock"]{gap:.4rem;flex-wrap:wrap;
  background:var(--fondo);border:1px solid var(--borde);border-radius:10px;padding:5px}
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .ci-panelm) [data-testid="stColumn"]{width:auto!important;flex:0 0 auto;min-width:0}
[class*="st-key-pv_"] button{border:0;background:transparent;box-shadow:none}
[class*="st-key-pv_"] button *{color:var(--texto-2)!important;font-weight:600}
[class*="st-key-pv_"] button:hover{background:#fff}
[class*="st-key-pv_"][class*="__on"] button{background:#fff;box-shadow:0 1px 3px rgba(20,35,60,.14)}
[class*="st-key-pv_"][class*="__on"] button *{color:var(--azul)!important}

.ci-bloque{display:grid;grid-template-columns:minmax(0,1fr) 28px minmax(0,1fr);align-items:center;gap:8px}
.ci-flecha{display:grid;place-items:center;color:var(--primario)}
.ci-flecha svg{width:22px;height:22px;stroke:currentColor;fill:none;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.ci-mini{background:#fff;border:1px solid var(--borde);border-radius:10px;padding:12px 14px;display:flex;flex-direction:column;gap:8px;min-height:0;box-shadow:0 1px 2px rgba(20,35,60,.04)}
.ci-etq{font-size:12px;font-weight:700;color:var(--primario);letter-spacing:.03em;text-transform:uppercase}
.ci-chips{display:flex;flex-wrap:wrap;gap:5px}
.ci-chips i{font-style:normal;font-size:11.5px;font-weight:600;padding:2px 10px;border-radius:999px;background:var(--fondo);border:1px solid var(--borde);color:var(--texto-2)}
.ci-chips i.on{background:var(--primario-claro);border-color:var(--primario-borde);color:var(--primario)}
.ci-campo{display:flex;align-items:center;gap:8px}
.ci-campo b{flex:none;width:34%;height:7px;border-radius:4px;background:var(--azul)}
.ci-campo span{flex:1;height:16px;border-radius:4px;background:var(--fondo);border:1px solid var(--borde)}
.ci-doc{display:flex;gap:10px;align-items:center}
.ci-doc em{font-style:normal;display:grid;place-items:center;flex:none;width:34px;height:42px;border-radius:3px;background:var(--azul-claro);border:1px solid var(--azul-borde);color:var(--azul);font-size:9px;font-weight:700}
.ci-lineas{display:flex;flex-direction:column;gap:5px;flex:1}
.ci-lineas b,.ci-lineas span{display:block;height:7px;border-radius:4px;background:#d6dde6}
.ci-lineas b{background:var(--azul);width:62%}
.ci-lineas span.c{width:66%}
.ci-lee{display:inline-flex;align-items:center;gap:5px;align-self:flex-start;font-size:12px;font-weight:600;color:var(--primario);background:var(--primario-claro);border:1px solid var(--primario-borde);border-radius:999px;padding:2px 9px}
.ci-lee svg{width:12px;height:12px;stroke:currentColor;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.ci-fila{display:grid;grid-template-columns:1fr 44px 44px;gap:4px;font-size:12.5px;color:var(--texto-2);align-items:center;padding-bottom:4px;border-bottom:1px solid var(--borde)}
.ci-fila.h{font-weight:700;color:var(--azul);font-size:12px}
.ci-fila u{text-decoration:none;text-align:right;font-variant-numeric:tabular-nums;color:var(--texto)}
.ci-ok{display:inline-flex;align-items:center;gap:4px;font-size:12.5px;font-weight:600;color:var(--ok);margin-top:auto}
.ci-ok svg{width:13px;height:13px;stroke:currentColor;fill:none;stroke-width:2.8;stroke-linecap:round;stroke-linejoin:round}
.ci-sep{border:0;border-top:1px solid var(--borde);margin:0!important;height:0}
.ci-sep+.ci-bloque{margin-top:.5rem}
.ci-sep{margin-top:.5rem!important}
.ci-pasos{list-style:none;margin:1.1rem 0 0;padding:0;display:flex;flex-direction:column;gap:9px}
.stApp .ci-pasos li{display:flex;gap:7px;align-items:flex-start;font-size:13.5px;line-height:1.35;color:var(--texto)}
.ci-pasos li b{flex:none;display:grid;place-items:center;width:22px;height:22px;border-radius:50%;background:var(--azul-claro);color:var(--azul);font-size:11.5px;font-weight:700}

/* vista previa del informe: hojas A4 en miniatura */
.ci-hojas{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.ci-hoja{background:#fff;border:1px solid var(--borde);border-radius:6px;box-shadow:0 4px 14px rgba(20,35,60,.08);padding:12px 11px;min-height:200px;display:flex;flex-direction:column;gap:5px}
.ci-hoja .t{font-size:11px;font-weight:700;color:var(--azul);line-height:1.25}
.ci-hoja .t small{display:block;font-size:9px;font-weight:500;color:var(--texto-3)}
.ci-hoja .banda{height:5px;border-radius:3px;background:var(--primario);width:34%}
.ci-hoja .fl{display:flex;justify-content:space-between;gap:6px;font-size:9.5px;color:var(--texto-2);border-bottom:1px solid var(--borde);padding-bottom:3px}
.ci-hoja .fl.t2{font-weight:700;color:var(--azul);background:var(--azul-claro);border:0;padding:2px 4px;border-radius:3px}
.ci-hoja .fl u{text-decoration:none;font-variant-numeric:tabular-nums;color:var(--texto)}
.ci-hoja .li{font-size:9.5px;color:var(--texto-2);display:flex;gap:5px;align-items:center}
.ci-hoja .li:before{content:"";width:5px;height:5px;background:var(--primario);border-radius:50%;flex:none}
.ci-barras{flex:none;display:flex;align-items:flex-end;gap:5px;height:54px;padding:4px 2px;border-bottom:1px solid var(--borde)}
.ci-barras i{flex:1;border-radius:2px 2px 0 0;background:var(--azul)}
.ci-barras i.r{background:var(--primario)}
.ci-kpis{display:grid;grid-template-columns:1fr 1fr;gap:5px}
.ci-kpis div{border:1px solid var(--borde);border-top:2px solid var(--primario);border-radius:4px;padding:4px 6px;font-size:8.5px;color:var(--texto-2)}
.ci-kpis b{display:block;font-size:11px;color:var(--azul)}
.ci-pie{margin-top:auto;font-size:8.5px;color:var(--texto-3);display:flex;justify-content:space-between}
.ci-pdf{display:inline-flex;align-items:center;gap:5px;font-size:11px;font-weight:700;color:#fff;background:var(--primario);border-radius:4px;padding:2px 8px;align-self:flex-start}


/* animaciones al cambiar de vista (cada vista tiene su propia animación para que se repita) */
@keyframes ciA{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@keyframes ciB{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@keyframes ciC{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.ci-v-simple{animation:ciA .45s ease both}.ci-v-lector{animation:ciB .45s ease both}.ci-v-informe{animation:ciC .45s ease both}
@keyframes ciH1{from{opacity:0;transform:translate(-40px,30px) rotate(-6deg)}to{opacity:1;transform:rotate(-2deg)}}
@keyframes ciH2{from{opacity:0;transform:translate(-60px,20px) rotate(0)}to{opacity:1;transform:rotate(2.5deg)}}
@keyframes ciH3{from{opacity:0;transform:translate(-80px,10px) rotate(2deg)}to{opacity:1;transform:rotate(6deg)}}
/* informe: hojas apiladas */
.ci-inf{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:20px;align-items:center}
.ci-pila{position:relative;height:340px;margin-left:6px}
.ci-pg{position:absolute;width:60%;height:300px;background:#fff;border:1px solid var(--borde);border-radius:6px;box-shadow:0 8px 22px rgba(20,35,60,.13);padding:12px 13px;display:flex;flex-direction:column;gap:6px;overflow:hidden}
.ci-pg.p1{left:0;top:34px;z-index:3;transform:rotate(-2deg);animation:ciH1 .6s .25s ease both}
.ci-pg.p2{left:17%;top:16px;z-index:2;transform:rotate(2.5deg);animation:ciH2 .6s .12s ease both}
.ci-pg.p3{left:34%;top:0;z-index:1;transform:rotate(6deg);animation:ciH3 .6s ease both}
.ci-pg .t{font-size:12px;font-weight:700;color:var(--azul);line-height:1.25}
.ci-pg .t small{display:block;font-size:10px;font-weight:500;color:var(--texto-3)}
.ci-pg .banda{height:5px;border-radius:3px;background:var(--primario);width:30%}
.ci-pg .fl{display:flex;justify-content:space-between;gap:6px;font-size:10.5px;color:var(--texto-2);border-bottom:1px solid var(--borde);padding-bottom:3px}
.ci-pg .fl.t2{font-weight:700;color:var(--azul);background:var(--azul-claro);border:0;padding:3px 5px;border-radius:3px}
.ci-pg .fl u{text-decoration:none;font-variant-numeric:tabular-nums;color:var(--texto)}
.ci-pg .ci-barras{height:70px}
.ci-sello{position:absolute;right:2%;bottom:6px;z-index:5;display:inline-flex;align-items:center;gap:6px;background:var(--primario);color:#fff;font-weight:700;font-size:12px;padding:6px 12px;border-radius:6px;box-shadow:0 6px 16px rgba(200,16,46,.3)}
.ci-lado h3{font-size:15px!important;margin:0 0 .5rem!important}
.ci-lista{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}
.stApp .ci-lista li{display:flex;gap:9px;align-items:center;font-size:13.5px;color:var(--texto)}
.ci-lista li svg{flex:none;width:18px;height:18px;padding:3px;border-radius:50%;background:var(--ok-claro);stroke:var(--ok);fill:none;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}

@media(max-width:959px){.ci-inf{grid-template-columns:1fr}.ci-bloque{grid-template-columns:1fr}.ci-flecha{transform:rotate(90deg)}.ci-hojas{grid-template-columns:1fr 1fr}}
"""

_I = {  # íconos de línea
    "logo": '<path d="M4 19.5V5a2 2 0 0 1 2-2h14v16H6a2 2 0 0 0-2 2.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20"/><path d="M9 8h7M9 12h5"/>',
    "lapiz": '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
    "factura": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M9 13h6M9 17h4"/>',
    "chispa": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M18 6l-2.5 2.5M8.5 15.5 6 18"/>',
    "flecha": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "informe": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M8 17v-3M12 17v-5M16 17v-2"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
}


def _plano(h):
    """Quita saltos y sangrías: el parser de Markdown rompería el HTML con líneas indentadas."""
    return "".join(l.strip() for l in h.splitlines())


def _svg(nombre):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{_I[nombre]}</svg>'


ICONOS_MENU = {  # íconos propios (línea) del menú lateral; la clave es el key del botón de navegación
    "nav_dash": "<rect x='3' y='3' width='7' height='9' rx='1.5'/><rect x='14' y='3' width='7' height='5' rx='1.5'/><rect x='14' y='12' width='7' height='9' rx='1.5'/><rect x='3' y='16' width='7' height='5' rx='1.5'/>",
    "nav_eeff": "<path d='M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z'/><path d='M14 3v5h5'/><path d='M9 17v-3M12 17v-5M15 17v-2'/>",
    "nav_registrar": "<path d='M12 20h9'/><path d='M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z'/>",
    "nav_subir": "<path d='M12 16V4'/><path d='M7 9l5-5 5 5'/><path d='M4 16v3a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-3'/>",
    "nav_libros": "<path d='M4 19.5V5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2.5z'/><path d='M4 19.5A2.5 2.5 0 0 0 6.5 22H19'/><path d='M9 8h6'/>",
    "nav_analisis": "<circle cx='11' cy='11' r='7'/><path d='M21 21l-4.3-4.3'/><path d='M8 13v-2M11 13V8M14 13v-3'/>",
    "nav_config": "<path d='M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0'/><circle cx='16' cy='6' r='2'/><circle cx='10' cy='12' r='2'/><circle cx='18' cy='18' r='2'/>",
}


_CSS_JS = ".st-key-ci_js_ia{position:absolute;height:0;overflow:hidden}"


def _css_iconos():
    from urllib.parse import quote
    reglas = []
    for clave, trazo in ICONOS_MENU.items():
        svg = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='1.9' "
               f"stroke-linecap='round' stroke-linejoin='round'>{trazo}</svg>")
        url = "url(\"data:image/svg+xml," + quote(svg, safe="/:=' ") + "\")"
        reglas.append(f'[data-testid="stSidebar"] .st-key-{clave} button p::before{{content:"";display:inline-block;width:18px;height:18px;'
                      f'margin-right:11px;vertical-align:-3.5px;background:currentColor;-webkit-mask:{url} center/contain no-repeat;'
                      f'mask:{url} center/contain no-repeat}}')
    return "\n".join(reglas)


def aplicar():
    """Inyecta el diseño. Llamar una vez por ejecución, justo después de st.set_page_config."""
    st.markdown(f"<style>{_CSS}\n{_css_iconos()}\n{_CSS_JS}</style>", unsafe_allow_html=True)


def _asiento(titulo="Asiento contable"):
    return f"""<div class="ci-mini"><span class="ci-etq">{titulo}</span>
      <div class="ci-fila h"><span>Cuenta</span><u>Debe</u><u>Haber</u></div>
      <div class="ci-fila"><span>Por cobrar / caja</span><u>1,180</u><u></u></div>
      <div class="ci-fila"><span>Impuesto</span><u></u><u>180</u></div>
      <div class="ci-fila"><span>Ventas</span><u></u><u>1,000</u></div>
      <span class="ci-ok">{_svg("check")}Debe = Haber</span></div>"""


def _pasos(*t):
    return '<ol class="ci-pasos">' + "".join(f"<li><b>{i}</b><span>{x}</span></li>" for i, x in enumerate(t, 1)) + "</ol>"


def _vista_simple():
    return f"""<div class="ci-vista ci-v-simple"><div class="ci-bloque">
      <div class="ci-mini"><span class="ci-etq">Tipo de operación</span>
        <div class="ci-chips"><i class="on">Venta</i><i>Compra</i><i>Gasto</i><i>Honorarios</i><i>Planilla</i></div>
        <span class="ci-etq">Datos</span>
        <div class="ci-campo"><b></b><span></span></div><div class="ci-campo"><b></b><span></span></div><div class="ci-campo"><b></b><span></span></div></div>
      <span class="ci-flecha">{_svg("flecha")}</span>{_asiento()}</div>
      {_pasos("Elige la operación: venta, compra, gasto, planilla y más.", "Llena los datos: documento, moneda, monto e impuesto.",
              "La app arma el asiento y tú lo registras.")}</div>"""


def _vista_lector():
    return f"""<div class="ci-vista ci-v-lector"><div class="ci-bloque">
      <div class="ci-mini"><span class="ci-etq">Documento</span>
        <div class="ci-doc"><em>PDF</em><div class="ci-lineas"><b></b><span></span><span class="c"></span></div></div>
        <span class="ci-lee">{_svg("chispa")}La IA lee el documento</span>
        <div class="ci-lineas"><span></span><span class="c"></span></div></div>
      <span class="ci-flecha">{_svg("flecha")}</span>{_asiento("Asiento propuesto")}</div>
      {_pasos("Sube facturas, boletas, recibos o vouchers.", "La IA lee cada documento y propone el asiento.",
              "Revisas, corriges si hace falta y registras.")}</div>"""


def _vista_informe():
    return f"""<div class="ci-vista ci-v-informe"><div class="ci-inf">
      <div class="ci-pila">
        <div class="ci-pg p3"><span class="t">Resultados e indicadores<small>Evolución mensual</small></span>
          <div class="ci-barras"><i style="height:48%"></i><i class="r" style="height:20%"></i><i style="height:82%"></i><i class="r" style="height:34%"></i><i style="height:64%"></i><i class="r" style="height:27%"></i></div>
          <div class="ci-kpis"><div>Ventas netas<b>30,300</b></div><div>Resultado<b>17,600</b></div></div></div>
        <div class="ci-pg p2"><span class="t">Estado de Resultados<small>Del periodo</small></span>
          <span class="fl"><span>Ventas</span><u>30,300</u></span><span class="fl"><span>Costo de ventas</span><u>-12,700</u></span>
          <span class="fl t2"><span>Utilidad bruta</span><u>17,600</u></span><span class="fl"><span>Gastos</span><u>-3,100</u></span><span class="fl t2"><span>Resultado</span><u>14,500</u></span></div>
        <div class="ci-pg p1"><span class="banda"></span><span class="t">Estado de Situación Financiera<small>Activo, pasivo y patrimonio</small></span>
          <span class="fl t2"><span>Activo corriente</span><u>35,754</u></span><span class="fl"><span>Efectivo</span><u>8,200</u></span><span class="fl"><span>Por cobrar</span><u>27,554</u></span>
          <span class="fl t2"><span>Pasivo</span><u>14,986</u></span><span class="fl"><span>Por pagar</span><u>11,818</u></span><span class="fl"><span>Impuestos</span><u>3,168</u></span>
          <span class="fl t2"><span>Patrimonio</span><u>20,768</u></span></div>
        <span class="ci-sello">{_svg("informe")} PDF</span></div>
      <div class="ci-lado"><h3>Qué incluye el informe</h3>
        <ul class="ci-lista"><li>{_svg("check")}Estado de Situación Financiera</li><li>{_svg("check")}Estado de Resultados</li>
          <li>{_svg("check")}Indicadores y evolución mensual</li><li>{_svg("check")}Cuentas por cobrar y por pagar</li><li>{_svg("check")}Conclusiones de la situación</li></ul>
        {_pasos("Elige el periodo: todo o un mes.", "Míralo en pantalla.", "Descárgalo en PDF para tu contador.")}</div></div></div>"""


VISTAS = {
    "simple": ("Así funciona el registro", "Modo simple en acción", _vista_simple),
    "lector": ("Así funciona el lector", "Lector de facturas", _vista_lector),
    "informe": ("Así se ve el informe", "Generador de informes financieros", _vista_informe),
}


def _ver(vista):
    """Clic en una pestaña: se muestra esa vista y se detiene el cambio automático."""
    st.session_state["ci_prev"] = vista
    st.session_state["ci_auto"] = False


SEGUNDOS = 3  # cada cuántos segundos cambia sola la vista previa


def _tarjeta(clave, num, icono, rojo, etiqueta, titulo, desc, elegir, activa, texto_boton):
    with st.container():
        st.markdown(_plano(f"""<div class="ci-marca{' ci-act' if activa else ''}"></div>
          <div class="ci-top">{f'<span class="ci-num">{num}</span>' if num else ''}<span class="ci-ico{' r' if rojo else ''}">{_svg(icono)}</span>
          <div class="ci-tit"><small>{etiqueta}</small><h2>{titulo}</h2></div></div>
          <p class="ci-desc">{desc}</p>"""), unsafe_allow_html=True)
        st.button(texto_boton, key=f"modo_{clave}", on_click=elegir, args=(clave,))


def inicio(elegir):
    """Página de Inicio: menú a la izquierda y vista previa interactiva a la derecha.
    `elegir("simple" | "lector")` guarda la elección y sigue con el alta de la empresa."""
    if st.session_state.get("ci_prev") not in VISTAS:
        st.session_state["ci_prev"] = "simple"
    izq, der = st.columns([4, 6], gap="large")
    with izq:
        st.markdown(_plano(f"""<div class="ci-cab"><span class="ci-logo">{_svg("logo")}</span>
          <h1>Laboratorio <span class="rojo">Contable</span></h1></div>
          <p class="ci-lema">Contabilidad automática con IA. Elige cómo registrar tus operaciones.</p>
          <p class="ci-eleccion">Dos formas de trabajar</p>"""), unsafe_allow_html=True)
        _tarjeta("simple", 1, "lapiz", False, "Primera forma", "Modo simple",
                 "Sin subir archivos: llenas los datos de cada operación y la app arma el asiento.",
                 elegir, False, "Usar el modo simple →")
        _tarjeta("lector", 2, "factura", True, "Segunda forma", "Lector de facturas",
                 "Subes la factura y la IA la lee: identifica el documento, los importes y propone el asiento.",
                 elegir, False, "Usar el lector de facturas →")
    with der:
        st.session_state["ci_fresh"] = True
        st.session_state.setdefault("ci_auto", True)
        st.fragment(run_every=SEGUNDOS)(_panel)()


def _panel():
    """Panel de vista previa. Cambia solo cada pocos segundos hasta que la persona hace clic en una pestaña."""
    orden = list(VISTAS)
    if st.session_state.pop("ci_fresh", False):
        st.session_state["ci_t0"] = time.time()        # empieza a contar desde que se abre el Inicio
        st.session_state["ci_prev"] = orden[0]
    elif st.session_state.get("ci_auto", True):         # la vista depende del tiempo transcurrido (no se salta ni repite)
        st.session_state["ci_prev"] = orden[int((time.time() - st.session_state.get("ci_t0", time.time())) // SEGUNDOS) % len(orden)]
    prev = st.session_state["ci_prev"]
    with st.container():
        titulo, _, vista = VISTAS[prev]
        st.markdown(_plano(f"""<div class="ci-panelm"></div><h2 class="ci-ptit">{titulo}</h2>"""), unsafe_allow_html=True)
        tabs = st.columns(3)
        for c, (k, (_, nombre, _f)) in zip(tabs, VISTAS.items()):
            c.button(nombre, key=f"pv_{k}" + ("__on" if k == prev else ""), on_click=_ver, args=(k,))
        st.markdown(_plano(vista()), unsafe_allow_html=True)


_JS_IA = """
<script>
(function(){
  var P = window.parent, D = P.document;
  if (P.__ciIA) { try { P.__ciIA.disconnect(); } catch(e){} }
  var CSS = '.ci-ia{display:inline-block;margin-left:9px;padding:1px 7px;border-radius:3px;background:#c8102e;color:#fff;'
          + 'font:600 10px/16px Poppins,sans-serif;letter-spacing:.06em;vertical-align:1px}'
          + '.ci-ia-flot{position:absolute;top:50%;transform:translateY(-50%);pointer-events:none;margin:0}';
  if (!D.getElementById('ci-ia-css')) { var st = D.createElement('style'); st.id = 'ci-ia-css'; st.textContent = CSS; D.head.appendChild(st); }
  var TXT = 'Registro inteligente';
  function badge(cls){ var s = D.createElement('span'); s.className = cls; s.textContent = 'IA'; return s; }
  function pasar(){
    D.querySelectorAll('[role=option] [data-item-hl]').forEach(function(el){
      if (el.textContent.trim() === TXT && !el.querySelector('.ci-ia')) el.appendChild(badge('ci-ia'));
    });
    D.querySelectorAll('input[role=combobox]').forEach(function(inp){
      var g = inp.parentElement, ya = g.querySelector('.ci-ia-flot');
      if (inp.value === TXT) {
        if (!ya) {
          var cs = P.getComputedStyle(inp), c = D.createElement('canvas').getContext('2d');
          c.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
          var b = badge('ci-ia ci-ia-flot');
          b.style.left = (parseFloat(cs.paddingLeft) + c.measureText(TXT).width + 9) + 'px';
          if (P.getComputedStyle(g).position === 'static') g.style.position = 'relative';
          g.appendChild(b);
        }
      } else if (ya) ya.remove();
    });
  }
  var mo = new P.MutationObserver(pasar); mo.observe(D.body, {childList:true, subtree:true, attributes:true, attributeFilter:['value']});
  P.__ciIA = mo; pasar(); setInterval(pasar, 600);
})();
</script>
"""


def insignia_ia():
    """Pone una etiqueta roja pequeña «IA» junto a «Registro inteligente» en el selector de tipo de operación."""
    import streamlit.components.v1 as components
    with st.container(key="ci_js_ia"):
        components.html(_JS_IA, height=0)
