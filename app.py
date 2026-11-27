# -*- coding: utf-8 -*-
"""TexDiag - interfaz visual. Las reglas viven en texdiag_reglas.clp; aquí solo se presenta el resultado."""
import html
import re
from pathlib import Path

import clips
import streamlit as st
from visuals import DIAG_PARTS, PARTS, SYMPTOM_HINT, legend_html, machine_svg, seam_svg, to_img

st.set_page_config(page_title="TexDiag | Diagnóstico de máquinas de coser", page_icon="🧵", layout="wide")

SYMPTOM_GROUPS = {
    "Puntada": {"S1": "Puntada saltada", "S8": "Puntada irregular", "S3": "Lazadas en el revés de la tela"},
    "Hilo y aguja": {"S2": "Hilo superior roto", "S12": "Hilo deshilachado", "S9": "Hilo de bobina enredado", "S5": "Aguja doblada o rota"},
    "Tela y avance": {"S4": "Tela fruncida", "S10": "Tela que no avanza bien"},
    "Máquina": {"S6": "Manchas de aceite", "S7": "Ruido anormal", "S11": "Máquina dura o trabada"},
}
SYMPTOMS = {c: d for g in SYMPTOM_GROUPS.values() for c, d in g.items()}
CLP_FILE = Path(__file__).with_name("texdiag_reglas.clp")
EXAMPLES = {
    "Aguja defectuosa": ["S1", "S5"],
    "Varias causas a la vez": ["S2", "S3", "S8"],
    "Falla mecánica con aguja": ["S1", "S5", "S7"],
    "Máquina trabada": ["S11", "S7"],
    "Un solo síntoma (no concluyente)": ["S1"],
}
ACCENTS = [("Tension", "Tensión"), ("tension", "tensión"), ("erroneo", "erróneo"), ("Presion", "Presión"),
           ("presion", "presión"), ("ubricacion", "ubricación"), ("aquina", "áquina"), ("ecanica", "ecánica"),
           ("sincronizacion", "sincronización"), ("guias", "guías"), ("tecnico", "técnico"), ("segun", "según"),
           ("ademas", "además"), ("informacion", "información"), ("sintomas", "síntomas"), ("Sintomas", "Síntomas")]
NOTICE_STYLE = {"seguridad": ("warn", "Seguridad"), "multiples-causas": ("info", "Varias causas"),
                "prioridad-mecanica": ("crit", "Prioridad"), "no-concluyente": ("neutral", "Sin conclusión")}


def fx(text):
    """Restituye tildes en los textos que CLIPS entrega sin ellas (solo presentación)."""
    for a, b in ACCENTS:
        text = text.replace(a, b)
    return re.sub(r"\bmas\b", "más", text)


def esc(text):
    return html.escape(fx(str(text)))


CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&display=swap');
html, body, [class*="css"], .stMarkdown, button, label { font-family: 'IBM Plex Sans', 'Segoe UI', sans-serif; }
#MainMenu, footer { visibility: hidden; }
.block-container { padding-top: 2rem; max-width: 1180px; }
[data-testid="stSidebar"] { background: #ffffff; border-right: 1px solid #dfe3ea; }
[data-testid="stSidebar"] .stButton > button { width: 100%; border-radius: 8px; font-weight: 600; }
.brand { border-bottom: 2px dashed #b9c0cf; padding-bottom: 1.1rem; margin-bottom: 1.6rem; }
.brand h1 { font-size: 2.1rem; font-weight: 700; color: #1f2a44; margin: 0; letter-spacing: -0.02em; }
.brand p { color: #5a6379; margin: .35rem 0 0; font-size: 1.02rem; }
.grp { font-weight: 600; color: #1f2a44; margin: 1rem 0 .1rem; font-size: .95rem; border-left: 3px solid #c8372d; padding-left: .5rem; }
.kpis { display: grid; grid-template-columns: repeat(4, 1fr); gap: .8rem; margin: .4rem 0 1.4rem; }
.kpi { background: #fff; border: 1px solid #dfe3ea; border-radius: 10px; padding: .9rem 1rem; }
.kpi b { display: block; font-size: 1.9rem; color: #1f2a44; line-height: 1.1; }
.kpi span { color: #5a6379; font-size: .88rem; }
.sec { font-size: 1.2rem; font-weight: 700; color: #1f2a44; margin: 1.6rem 0 .7rem; }
.chips span { display: inline-block; background: #e8ebf3; color: #1f2a44; border-radius: 999px; padding: .2rem .75rem; margin: 0 .35rem .4rem 0; font-size: .88rem; }
.dx { background: #fff; border: 1px solid #dfe3ea; border-left: 5px solid #1f2a44; border-radius: 10px; padding: 1rem 1.2rem; margin-bottom: .8rem; }
.dx .code { color: #5a6379; font-size: .85rem; font-weight: 600; }
.dx h4 { margin: .1rem 0 .4rem; color: #1c2333; font-size: 1.15rem; }
.rule { display: inline-block; background: #f0f2f7; border: 1px dashed #aab2c5; border-radius: 6px; padding: 0 .45rem; margin-right: .3rem; font-size: .8rem; color: #3a4460; }
.tx { background: #fff; border: 1px solid #dfe3ea; border-radius: 10px; padding: 1rem 1.2rem; margin-bottom: .8rem; }
.tx.tech { border-color: #c8372d; background: #fff8f7; }
.tx h4 { margin: 0 0 .3rem; font-size: 1.08rem; color: #1c2333; }
.tx p { margin: .2rem 0 .5rem; color: #333c52; line-height: 1.5; }
.tag { display: inline-block; border-radius: 6px; padding: .1rem .55rem; font-size: .8rem; font-weight: 600; margin-right: .4rem; }
.tag.op { background: #e3f3ee; color: #1b6b5c; }
.tag.tech { background: #c8372d; color: #fff; }
.note { border-radius: 10px; padding: .8rem 1.1rem; margin-bottom: .6rem; border: 1px solid; line-height: 1.45; }
.note.warn { background: #fff7e6; border-color: #e5b252; color: #6b4a07; }
.note.info { background: #edf3fb; border-color: #9db8dd; color: #1f3a63; }
.note.crit { background: #fff0ee; border-color: #e08b83; color: #7a1f17; }
.note.neutral { background: #f1f2f5; border-color: #b9c0cf; color: #3a4460; }
.empty { background: #fff; border: 2px dashed #b9c0cf; border-radius: 14px; padding: 1.6rem 1.8rem; color: #333c52; }
.empty h3 { margin-top: 0; color: #1f2a44; }
.legal { color: #6b7388; font-size: .85rem; border-top: 2px dashed #b9c0cf; padding-top: .9rem; margin-top: 2rem; }
.legend { display: flex; flex-wrap: wrap; gap: .4rem; margin: .6rem 0 1rem; }
.leg { background: #fff; border: 1px solid #dfe3ea; border-radius: 6px; padding: .15rem .55rem; font-size: .82rem; color: #3a4460; }
.leg b { color: #1f2a44; margin-right: .2rem; }
.leg.on { border-color: #c8372d; background: #fff0ee; color: #7a1f17; }
.leg.on b { color: #c8372d; }
.gal { background: #fff; border: 1px solid #dfe3ea; border-radius: 10px; padding: .7rem .8rem .55rem; margin-bottom: .35rem; min-height: 190px; }
.gal.on { border-color: #1f2a44; box-shadow: inset 0 0 0 1px #1f2a44; }
.gal b { display: block; color: #1c2333; margin-top: .35rem; }
.gal span { color: #5a6379; font-size: .85rem; }
.stTabs [data-baseweb="tab"] { font-weight: 600; }
@media (max-width: 760px) { .kpis { grid-template-columns: repeat(2, 1fr); } }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)


def clear_selection():
    for c in SYMPTOMS:
        st.session_state[f"sym_{c}"] = False
    st.session_state.pop("texdiag_result", None)


def load_example():
    chosen = EXAMPLES[st.session_state["example_choice"]]
    for c in SYMPTOMS:
        st.session_state[f"sym_{c}"] = c in chosen


def toggle_symptom(code):
    st.session_state[f"sym_{code}"] = not st.session_state.get(f"sym_{code}", False)


def infer(codes):
    if not CLP_FILE.exists():
        raise FileNotFoundError(f"No se encontró {CLP_FILE.name} junto a app.py.")
    env = clips.Environment()
    env.load(str(CLP_FILE))
    env.reset()
    tpl = env.find_template("sintoma")
    for code in codes:
        tpl.assert_fact(codigo=clips.Symbol(code), nombre=SYMPTOMS[code])
    env.run()
    diagnostics, treatments, notices, fired = {}, {}, [], set()
    for fact in list(env.facts()):
        name = fact.template.name
        if name == "diagnostico":
            d = diagnostics.setdefault(str(fact["codigo"]), {"name": str(fact["nombre"]), "rules": set()})
            d["rules"].add(str(fact["regla"]))
            fired.add(str(fact["regla"]))
        elif name == "tratamiento":
            t = treatments.setdefault(str(fact["codigo"]), {"name": str(fact["nombre"]), "action": str(fact["accion"]), "rules": set()})
            t["rules"].add(str(fact["regla"]))
            fired.add(str(fact["regla"]))
        elif name == "aviso":
            notices.append({"tipo": str(fact["tipo"]), "texto": str(fact["texto"]), "regla": str(fact["regla"])})
            fired.add(str(fact["regla"]))
    return diagnostics, treatments, notices, sorted(fired, key=lambda r: int(r[1:]))


def chips(rules):
    return "".join(f"<span class='rule'>{esc(r)}</span>" for r in sorted(rules, key=lambda r: int(r[1:])))


# ---------- Barra lateral ----------
with st.sidebar:
    st.markdown("### Síntomas observados")
    st.caption("Marque todo lo que ve en la máquina.")
    selected = []
    for group, items in SYMPTOM_GROUPS.items():
        st.markdown(f"<div class='grp'>{group}</div>", unsafe_allow_html=True)
        for code, desc in items.items():
            if st.checkbox(f"{desc}", key=f"sym_{code}"):
                selected.append(code)
    st.write("")
    analyze = st.button("Diagnosticar", type="primary")
    st.button("Limpiar selección", on_click=clear_selection)
    st.divider()
    st.caption("¿Quiere ver cómo funciona?")
    st.selectbox("Casos de ejemplo", list(EXAMPLES), key="example_choice", label_visibility="collapsed")
    st.button("Cargar ejemplo", on_click=load_example)

# ---------- Cabecera ----------
st.markdown("<div class='brand'><h1>🧵 TexDiag</h1><p>Diagnóstico de fallas en máquinas de coser rectas industriales: causa probable, acción correctiva y por qué.</p></div>", unsafe_allow_html=True)

if analyze:
    if not selected:
        st.warning("Marque al menos un síntoma en el panel izquierdo para diagnosticar.")
    else:
        try:
            st.session_state["texdiag_result"] = (sorted(selected, key=lambda c: int(c[1:])),) + infer(selected)
        except Exception as exc:
            st.error(f"No se pudo ejecutar el motor de reglas. Detalle: {exc}")

tab_dx, tab_gal, tab_maq = st.tabs(["Diagnóstico", "Galería de síntomas", "Explorar la máquina"])
with tab_dx:
    if "texdiag_result" not in st.session_state:
        st.markdown("""<div class='empty'><h3>Empiece marcando lo que observa</h3>
        <p>1. Marque en el panel izquierdo los síntomas de la máquina.<br>2. Pulse <b>Diagnosticar</b>.<br>
        3. Reciba la causa probable, qué hacer y qué reglas respaldan el resultado.</p>
        <p>Si solo quiere probarlo, cargue un caso de ejemplo en el mismo panel.</p></div>""", unsafe_allow_html=True)
    else:
        sel, diagnoses, treatments, notices, fired = st.session_state["texdiag_result"]
        types = {n["tipo"] for n in notices}
        st.markdown(f"""<div class='kpis'>
          <div class='kpi'><b>{len(sel)}</b><span>síntomas marcados</span></div>
          <div class='kpi'><b>{len(diagnoses)}</b><span>causas probables</span></div>
          <div class='kpi'><b>{len(treatments)}</b><span>acciones sugeridas</span></div>
          <div class='kpi'><b>{len(fired)}</b><span>reglas activadas</span></div></div>""", unsafe_allow_html=True)
        st.markdown("<div class='chips'>" + "".join(f"<span>{esc(SYMPTOMS[c])}</span>" for c in sel) + "</div>", unsafe_allow_html=True)

        if "prioridad-mecanica" in types or "no-concluyente" in types:
            for n in notices:
                if n["tipo"] in ("prioridad-mecanica", "no-concluyente"):
                    css, title = NOTICE_STYLE[n["tipo"]]
                    st.markdown(f"<div class='note {css}'><b>{title}.</b> {esc(n['texto'])}</div>", unsafe_allow_html=True)

        if diagnoses:
            st.markdown("<div class='sec'>Causas probables</div>", unsafe_allow_html=True)
            cols = st.columns(2)
            for i, (code, info) in enumerate(sorted(diagnoses.items(), key=lambda kv: int(kv[0][1:]))):
                with cols[i % 2]:
                    st.markdown(f"<div class='dx'><div class='code'>{code}</div><h4>{esc(info['name'])}</h4>Respaldado por: {chips(info['rules'])}</div>", unsafe_allow_html=True)

            active = {p for d in diagnoses for p in DIAG_PARTS.get(d, [])}
            st.markdown("<div class='sec'>Dónde mirar en la máquina</div>", unsafe_allow_html=True)
            st.markdown(to_img(machine_svg(active), "820px") + legend_html(active), unsafe_allow_html=True)
            st.caption("Esquema ilustrativo: las piezas en rojo son las implicadas en el diagnóstico.")

        if treatments:
            st.markdown("<div class='sec'>Qué hacer</div>", unsafe_allow_html=True)
            first_t6 = "prioridad-mecanica" in types
            for code, info in sorted(treatments.items(), key=lambda kv: (0 if first_t6 and kv[0] == "T6" else 1, int(kv[0][1:]))):
                tech = code == "T6"
                tag = "<span class='tag tech'>Requiere técnico de mantenimiento</span>" if tech else "<span class='tag op'>Lo puede resolver el operario</span>"
                st.markdown(f"<div class='tx {'tech' if tech else ''}'><h4>{esc(info['name'])}</h4><p>{esc(info['action'])}</p>{tag}{chips(info['rules'])}</div>", unsafe_allow_html=True)

        other = [n for n in notices if n["tipo"] not in ("prioridad-mecanica", "no-concluyente")]
        if other:
            st.markdown("<div class='sec'>Avisos</div>", unsafe_allow_html=True)
            for n in other:
                css, title = NOTICE_STYLE.get(n["tipo"], ("neutral", "Aviso"))
                st.markdown(f"<div class='note {css}'><b>{title}.</b> {esc(n['texto'])} <span class='rule'>{esc(n['regla'])}</span></div>", unsafe_allow_html=True)

        with st.expander("Por qué llegó a este resultado"):
            st.markdown("Reglas que se activaron, en el orden de la base de conocimiento: " + (chips(fired) or "ninguna"), unsafe_allow_html=True)
            st.caption("R1 a R15 deducen la causa a partir de los síntomas, R16 a R25 asignan la acción y R26 a R30 emiten avisos de control.")


with tab_gal:
    st.markdown("<div class='sec'>Así se ve cada síntoma</div>", unsafe_allow_html=True)
    st.caption("Ilustraciones esquemáticas. Pulse «Marcar» para agregar un síntoma y luego pulse Diagnosticar en el panel izquierdo.")
    gcols = st.columns(4)
    for i, (code, desc) in enumerate(sorted(SYMPTOMS.items(), key=lambda kv: int(kv[0][1:]))):
        on = st.session_state.get(f"sym_{code}", False)
        with gcols[i % 4]:
            st.markdown(f"<div class='gal{' on' if on else ''}'>{to_img(seam_svg(code))}<b>{esc(desc)}</b><span>{esc(SYMPTOM_HINT[code])}</span></div>", unsafe_allow_html=True)
            st.button("Quitar" if on else "Marcar", key=f"g_{code}", on_click=toggle_symptom, args=(code,))

with tab_maq:
    st.markdown("<div class='sec'>Explore la máquina pieza por pieza</div>", unsafe_allow_html=True)
    part = st.radio("Pieza", list(PARTS), format_func=lambda p: f"{PARTS[p][0]}. {PARTS[p][1]}", horizontal=True, label_visibility="collapsed")
    mc1, mc2 = st.columns([3, 2])
    with mc1:
        st.markdown(to_img(machine_svg({part})), unsafe_allow_html=True)
    with mc2:
        num, pname, pdesc = PARTS[part]
        related = ", ".join(d for d, ps in DIAG_PARTS.items() if part in ps)
        st.markdown(f"<div class='dx'><div class='code'>Pieza {num}</div><h4>{esc(pname)}</h4>{esc(pdesc)}<br><br>Interviene en los diagnósticos: <b>{related}</b></div>", unsafe_allow_html=True)
    st.markdown(legend_html({part}), unsafe_allow_html=True)
    st.caption("Esquema ilustrativo de una máquina recta industrial; no corresponde a un modelo ni a un plano del fabricante.")

st.markdown("<div class='legal'>TexDiag orienta, no sustituye al técnico de mantenimiento. Apague la máquina antes de intervenir y siga el manual del fabricante.</div>", unsafe_allow_html=True)
