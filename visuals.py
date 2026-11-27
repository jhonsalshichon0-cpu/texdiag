# -*- coding: utf-8 -*-
"""Ilustraciones de TexDiag dibujadas en SVG (sin imágenes externas). Son esquemas ilustrativos, no planos del fabricante."""
import base64
import math

RED, INK, GREY, FILL = "#c8372d", "#1f2a44", "#8b93a7", "#e8ebf3"

PARTS = {  # id: (número, nombre, descripción)
    "aguja": (1, "Aguja", "Arrastra el hilo para formar la puntada. Doblada, despuntada o mal colocada salta puntadas o rompe el hilo."),
    "hilo": (2, "Hilo y carrete", "El calibre del hilo debe ser compatible con el de la aguja; si no, se deshilacha y se rompe."),
    "guias": (3, "Guías de hilo", "Marcan la ruta del hilo hasta la aguja. Si se salta una guía, el hilo roza de más y se rompe."),
    "tension": (4, "Disco de tensión", "Regula cuánto se tensa el hilo superior. Muy flojo deja lazadas; muy apretado lo rompe."),
    "prensatelas": (5, "Prensatelas", "Sujeta la tela contra los dientes. Con demasiada presión la tela se frunce."),
    "dientes": (6, "Dientes de arrastre", "Empujan la tela en cada puntada. Con pelusa o desgaste la tela avanza de forma despareja."),
    "garfio": (7, "Garfio", "Captura el bucle del hilo bajo la aguja. Si pierde la sincronía hay ruido y puntadas saltadas: requiere técnico."),
    "bobina": (8, "Caja de bobina", "Alimenta el hilo inferior. Mal colocada, enreda el hilo y deja lazadas en el revés."),
    "aceite": (9, "Lubricación", "Reduce la fricción de las piezas móviles. Sin aceite la máquina se endurece; con exceso mancha la tela."),
}
DIAG_PARTS = {"D1": ["aguja"], "D2": ["tension"], "D3": ["guias"], "D4": ["aceite"], "D5": ["prensatelas", "dientes"],
              "D6": ["garfio"], "D7": ["bobina"], "D8": ["aguja", "hilo"], "D9": ["dientes"], "D10": ["aceite"]}
SYMPTOM_HINT = {
    "S1": "Faltan puntadas en la línea.", "S2": "El hilo se corta y la costura se interrumpe.", "S3": "Bucles sueltos en el lado de abajo.",
    "S4": "La tela se arruga junto a la costura.", "S5": "La aguja se ve torcida o sin punta.", "S6": "Marcas oscuras de aceite en la tela.",
    "S7": "Golpeteo o chirrido al coser.", "S8": "Puntadas de largo desigual.", "S9": "Hilo inferior hecho un nudo.",
    "S10": "La tela se atasca o se amontona.", "S11": "El volante gira con esfuerzo o no gira.", "S12": "El hilo se abre en fibras sueltas.",
}


def to_img(svg, width="100%"):
    """Devuelve la etiqueta <img> con el SVG incrustado; se ve igual en cualquier navegador."""
    b64 = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return f"<img src='data:image/svg+xml;base64,{b64}' style='width:{width};max-width:100%'/>"


def machine_svg(active=frozenset()):
    a = set(active)
    col = lambda p, base=GREY: RED if p in a else base
    sw = lambda p, n=2: n + 2 if p in a else n
    body = ("M60,84 Q60,70 74,70 H586 Q600,70 600,84 V270 Q600,284 586,284 H54 Q40,284 40,270 V264 Q40,250 54,250 "
            "H520 V136 H155 V193 Q155,205 143,205 H72 Q60,205 60,193 Z")
    teeth = "".join(f"<rect x='{116 + 10 * i}' y='244' width='6' height='6' fill='{col('dientes', '#6b7388')}'/>" for i in range(5))
    drops = "".join(f"<circle cx='{x}' cy='{y}' r='4' fill='{col('aceite', '#b9a37a')}'/>" for x, y in [(330, 103), (200, 103), (560, 190)])
    badges = {"aguja": (88, 226), "hilo": (462, 24), "guias": (360, 38), "tension": (275, 34), "prensatelas": (182, 222),
              "dientes": (186, 262), "garfio": (140, 316), "bobina": (105, 346), "aceite": (385, 309)}
    bd = "".join(f"<circle cx='{x}' cy='{y}' r='10' fill='{RED if p in a else INK}'/><text x='{x}' y='{y + 4}' text-anchor='middle' "
                 f"font-size='12' font-weight='700' fill='#fff' font-family='Arial,sans-serif'>{PARTS[p][0]}</text>" for p, (x, y) in badges.items())
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 690 360'><rect width='690' height='360' rx='14' fill='#fafbfc'/>"
            f"<path d='{body}' fill='{FILL}' stroke='{GREY}' stroke-width='2'/>"
            f"<circle cx='630' cy='103' r='36' fill='#fff' stroke='{GREY}' stroke-width='3'/><circle cx='630' cy='103' r='6' fill='{GREY}'/>"
            f"<rect x='330' y='292' width='110' height='34' rx='6' fill='#fff' stroke='{col('aceite')}' stroke-width='{sw('aceite')}'/>"
            f"<rect x='414' y='14' width='32' height='44' rx='4' fill='#fff' stroke='{col('hilo')}' stroke-width='{sw('hilo')}'/>"
            f"<line x1='430' y1='58' x2='430' y2='70' stroke='{GREY}' stroke-width='3'/>"
            f"<path d='M414,34 L360,56 L275,56 L205,56 L172,100 L105,100 L105,236' fill='none' stroke='#6c8ebf' stroke-width='1.5' stroke-dasharray='5 3'/>"
            + "".join(f"<circle cx='{x}' cy='{y}' r='4' fill='#fff' stroke='{col('guias')}' stroke-width='{sw('guias', 1.5)}'/>" for x, y in [(360, 56), (205, 56), (172, 100), (105, 100)])
            + f"<rect x='266' y='46' width='18' height='8' rx='2' fill='#fff' stroke='{col('tension')}' stroke-width='{sw('tension')}'/>"
            f"<rect x='266' y='58' width='18' height='8' rx='2' fill='#fff' stroke='{col('tension')}' stroke-width='{sw('tension')}'/>"
            f"<line x1='105' y1='205' x2='105' y2='232' stroke='{GREY}' stroke-width='6'/>"
            f"<line x1='105' y1='232' x2='105' y2='247' stroke='{col('aguja', INK)}' stroke-width='{sw('aguja', 2.5)}'/>"
            f"<line x1='138' y1='205' x2='138' y2='230' stroke='{GREY}' stroke-width='4'/>"
            f"<rect x='114' y='230' width='50' height='14' rx='3' fill='#fff' stroke='{col('prensatelas')}' stroke-width='{sw('prensatelas')}'/>"
            f"{teeth}{drops}"
            f"<circle cx='105' cy='306' r='22' fill='#fff' stroke='{col('garfio')}' stroke-width='{sw('garfio')}'/>"
            f"<rect x='92' y='296' width='26' height='20' rx='4' fill='#fff' stroke='{col('bobina')}' stroke-width='{sw('bobina')}'/>{bd}</svg>")


def legend_html(active=frozenset()):
    items = "".join(f"<span class='leg{' on' if p in active else ''}'><b>{n}</b> {name}</span>"
                    for p, (n, name, _) in sorted(PARTS.items(), key=lambda kv: kv[1][0]))
    return f"<div class='legend'>{items}</div>"


def seam_svg(code):
    """Muestra esquemática de cómo se ve cada síntoma. Solo ilustra; no es una foto real."""
    W, H, y = 150, 74, 38
    st = lambda d, c=INK, w=3: f"<line x1='10' y1='{y}' x2='140' y2='{y}' stroke='{c}' stroke-width='{w}' stroke-dasharray='{d}' stroke-linecap='round'/>"
    reg = "9 5 " * 9
    o = ""
    if code == "S1": o = st("9 5 9 5 9 33 9 5 9 5") + f"<text x='75' y='{y + 4}' font-size='14' fill='{RED}' text-anchor='middle'>✕</text>"
    elif code == "S2": o = f"<line x1='10' y1='{y}' x2='82' y2='{y}' stroke='{INK}' stroke-width='3' stroke-dasharray='9 5' stroke-linecap='round'/><path d='M82,{y} q4,-9 8,0 t8,0 t8,-3' stroke='{RED}' fill='none' stroke-width='1.5'/>"
    elif code == "S3": o = f"<rect width='{W}' height='{H}' rx='8' fill='#e4dccd'/><path d='M10,{y} " + "".join("q7,24 14,0 " for _ in range(9)) + f"' stroke='{INK}' fill='none' stroke-width='2'/>"
    elif code == "S4": o = "<path d='M0,22 " + "".join(f"Q{x + 8},{14 if i % 2 else 30} {x + 16},22 " for i, x in enumerate(range(0, 150, 16))) + f"' stroke='{GREY}' fill='none' stroke-width='2'/><path d='M0,52 " + "".join(f"Q{x + 8},{44 if i % 2 else 60} {x + 16},52 " for i, x in enumerate(range(0, 150, 16))) + f"' stroke='{GREY}' fill='none' stroke-width='2'/>" + st(reg)
    elif code == "S5": o = f"<path d='M70,8 L70,44 Q70,56 84,66' stroke='{INK}' fill='none' stroke-width='5' stroke-linecap='round'/><ellipse cx='70' cy='16' rx='1.8' ry='4' fill='#fff'/><text x='112' y='40' font-size='11' fill='{RED}' text-anchor='middle'>torcida</text>"
    elif code == "S6": o = st(reg) + "".join(f"<ellipse cx='{x}' cy='{yy}' rx='{r}' ry='{r * 0.7}' fill='#6b5a3a' opacity='.55'/>" for x, yy, r in [(38, 22, 9), (82, 54, 12), (118, 26, 7)])
    elif code == "S7": o = f"<rect x='18' y='28' width='22' height='18' rx='3' fill='{GREY}'/>" + "".join(f"<path d='M{46 + 14 * i},{y - 10 - 3 * i} q{6 + 2 * i},{10 + 3 * i} 0,{20 + 6 * i}' stroke='{INK}' fill='none' stroke-width='2.2' stroke-linecap='round'/>" for i in range(3))
    elif code == "S8": o = st("5 6 13 4 7 9 15 3 6 8 10")
    elif code == "S9": o = "<path d='M" + " L".join(f"{20 + 9 * t / 1.0 + 9 * math.cos(t * 2.4):.1f},{y + 15 * math.sin(t * 2.4):.1f}" for t in [k / 6 for k in range(0, 76)]) + f"' stroke='{INK}' fill='none' stroke-width='1.8' stroke-linejoin='round'/>"
    elif code == "S10": o = f"<line x1='10' y1='{y}' x2='60' y2='{y}' stroke='{INK}' stroke-width='3' stroke-dasharray='9 5' stroke-linecap='round'/>" + "".join(f"<line x1='{64 + i * 3}' y1='{y - 12}' x2='{64 + i * 3 + 4}' y2='{y + 12}' stroke='{INK}' stroke-width='2'/>" for i in range(8))
    elif code == "S11": o = f"<circle cx='75' cy='{y}' r='24' fill='#fff' stroke='{GREY}' stroke-width='4'/><circle cx='75' cy='{y}' r='4' fill='{GREY}'/><line x1='57' y1='{y - 18}' x2='93' y2='{y + 18}' stroke='{RED}' stroke-width='4'/>"
    elif code == "S12": o = st(reg) + "".join(f"<path d='M{x},{y} l{dx},{dy}' stroke='{INK}' stroke-width='1' opacity='.7'/>" for x, dx, dy in [(30, 5, -14), (52, -4, 15), (76, 6, -13), (98, -5, 14), (120, 4, -15)])
    base = "<rect width='150' height='74' rx='8' fill='#eef0f5'/>" if code not in ("S3",) else ""
    return f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {W} {H}'>{base}{o}</svg>"
