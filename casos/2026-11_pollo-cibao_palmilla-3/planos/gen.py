#!/usr/bin/env python3
"""Genera el diagrama unifilar E-01 (bypass de reactor) en SVG/HTML."""

W, H = 1587, 1123
FONT = "'Liberation Sans Narrow','Arial Narrow',Arial,sans-serif"
out = []


def add(s):
    out.append(s)


def line(x1, y1, x2, y2, w=1.6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="{w}"{d}/>')


def rect(x, y, w, h, sw=1.2, fill="none", dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#000" stroke-width="{sw}"{d}/>')


def text(x, y, s, size=11, anchor="start", bold=False):
    b = ' font-weight="bold"' if bold else ""
    s = s.replace("&", "&amp;")
    add(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}"{b}>{s}</text>')


def dot(x, y, r=3.2):
    add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#000"/>')


def breaker(x, y, tag, lines, left=False):
    """Interruptor automático IEC, dibujado abierto. Altura 80."""
    line(x, y, x, y + 22)
    c = 4
    line(x - c, y + 22 - c, x + c, y + 22 + c, 1.4)
    line(x - c, y + 22 + c, x + c, y + 22 - c, 1.4)
    line(x, y + 58, x - 16, y + 26)          # cuchilla
    line(x, y + 58, x, y + 80)
    if left:
        text(x - 26, y + 36, tag, 13, "end", True)
        for i, s in enumerate(lines):
            text(x - 26, y + 50 + 12 * i, s, 10, "end")
    else:
        text(x + 14, y + 36, tag, 13, bold=True)
        for i, s in enumerate(lines):
            text(x + 14, y + 50 + 12 * i, s, 10)


def coil(x, y, n=3, r=8, core=True):
    """Inductor vertical con n espiras desde y. Devuelve y final."""
    d = f"M {x} {y} "
    for i in range(n):
        d += f"A {r} {r} 0 0 1 {x} {y + 2 * r * (i + 1)} "
    add(f'<path d="{d}" fill="none" stroke="#000" stroke-width="1.6"/>')
    if core:
        line(x - 5, y, x - 5, y + 2 * r * n, 1.2)
        line(x - 9, y, x - 9, y + 2 * r * n, 1.2)
    return y + 2 * r * n


def vfd(x, y, tag):
    w, h = 40, 44
    rect(x - w / 2, y, w, h, 1.4)
    line(x - w / 2, y + h, x + w / 2, y, 1)
    text(x - 11, y + 16, "~", 15, "middle")
    text(x + 11, y + 38, "~", 15, "middle")
    text(x + 24, y + 26, tag, 10, bold=True)
    return y + h


def motor(x, y, tag, ph="3~"):
    add(f'<circle cx="{x}" cy="{y}" r="18" fill="none" stroke="#000" stroke-width="1.5"/>')
    text(x, y - 1, "M", 13, "middle", True)
    text(x, y + 12, ph, 9, "middle")
    text(x + 22, y + 4, tag, 10, bold=True)


add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
    f'font-family="{FONT}" fill="#000">')
add(f'<rect width="{W}" height="{H}" fill="#fff"/>')

# ---------- Marco y zonas ----------
rect(20, 20, W - 40, H - 40, 1.0)
rect(40, 40, W - 80, H - 80, 2.0)
cols = 8
for i in range(cols + 1):
    x = 40 + i * (W - 80) / cols
    if 0 < i < cols:
        line(x, 20, x, 40, 0.8)
        line(x, H - 40, x, H - 20, 0.8)
for i in range(cols):
    x = 40 + (i + 0.5) * (W - 80) / cols
    text(x, 34, str(i + 1), 11, "middle")
    text(x, H - 26, str(i + 1), 11, "middle")
rows = "ABCDEF"
for i in range(len(rows) + 1):
    y = 40 + i * (H - 80) / len(rows)
    if 0 < i < len(rows):
        line(20, y, 40, y, 0.8)
        line(W - 40, y, W - 20, y, 0.8)
for i, r in enumerate(rows):
    y = 40 + (i + 0.5) * (H - 80) / len(rows) + 4
    text(30, y, r, 11, "middle")
    text(W - 30, y, r, 11, "middle")

# ---------- Acometida y principales ----------
X0, XB = 260, 470
XM = (X0 + XB) // 2
line(XM, 62, XM, 120)
add(f'<path d="M {XM-6} 92 L {XM} 104 L {XM+6} 92 Z" fill="#000"/>')
text(XM + 14, 70, "ACOMETIDA 240 VAC, 3F, 60 Hz", 11, bold=True)
text(XM + 14, 83, "DESDE TRANSFORMADOR DE LA GRANJA", 10)
text(XM + 14, 96, "Cu 35 mm²", 9)
dot(XM, 120)
line(X0, 120, XB, 120)
line(X0, 120, X0, 150)
line(XB, 120, XB, 150)
breaker(X0, 150, "Q1", ["PRINCIPAL – RAMA REACTOR", "TERASAKI E250-SF (EXISTENTE)", "3P, In = 175 A", "NORMALMENTE CERRADO"], left=True)
breaker(XB, 150, "Q3", ["PRINCIPAL – BYPASS", "TERASAKI E250-SF (NUEVO)", "3P, In = 175 A", "NORMALMENTE ABIERTO"])
# enclavamiento mecánico Q1–Q3
line(X0 - 8, 192, XB - 8, 192, 1.0, "6 4")
add(f'<path d="M {XM-5} 186 L {XM+5} 192 L {XM-5} 198 Z" fill="none" stroke="#000" stroke-width="1"/>')
text(XM, 182, "ENCLAVAMIENTO MECÁNICO", 9, "middle", True)
text(XM, 210, "Q1 / Q3 NO CIERRAN A LA VEZ", 8.5, "middle")

# ---------- Alarma ----------
AX = 580
rect(AX - 75, 270, 70, 88, 1.0, dash="4 3")
for i, (lab, yy) in enumerate([("AL-Q1", 280), ("AL-Q3", 320)]):
    pass
# dos contactos NA en paralelo
cx1, cx2 = AX - 55, AX - 25
for cx in (cx1, cx2):
    line(cx, 282, cx, 298, 1.4)
    line(cx, 298, cx + 8, 312, 1.4)
    line(cx, 312, cx, 342, 1.4)
line(cx1, 282, cx2, 282, 1.2)
line(cx1, 342, cx2, 342, 1.2)
text(cx1 - 2, 278, "AL-Q1", 8, "middle", True)
text(cx2 + 6, 278, "AL-Q3", 8, "middle", True)
line(cx2, 282, AX + 20, 282, 1.2)
line(cx2, 342, AX + 20, 342, 1.2)
rect(AX + 20, 266, 190, 92, 1.3)
text(AX + 115, 292, "CONTROLADOR DE CLIMA SKOV", 11, "middle", True)
text(AX + 115, 308, "ENTRADA DIGITAL DE ALARMA", 10, "middle")
text(AX + 115, 322, "\"DISPARO INTERRUPTOR PRINCIPAL\"", 10, "middle")
text(AX + 115, 346, "CONTACTOS AL DE Q1 Y Q3 EN PARALELO", 8.5, "middle")

# ---------- Rama reactor ----------
line(X0, 230, X0, 262)
ye = coil(X0, 262, 3, 9)
text(X0 + 16, 277, "LR1", 13, bold=True)
text(X0 + 16, 291, "REACTOR DE LÍNEA TCI KDRF28H", 10)
text(X0 + 16, 303, "75 A, 5 % Z, 240 V (EXISTENTE)", 10)
line(X0, ye, X0, 350)
breaker(X0, 350, "Q2", ["SALIDA REACTOR", "TERASAKI E250-SF (NUEVO)", "3P, In = 175 A", "NORMALMENTE CERRADO"])
line(X0, 430, X0, 600)

# ---------- Rama bypass ----------
line(XB, 230, XB, 600)
dot(X0, 600)
dot(XB, 600)

# ---------- Barra ----------
XB0, XB1 = 200, 1290
line(XB0, 600, XB1, 600, 4.5)
text(XB1 - 4, 590, "BARRA PRINCIPAL 240 VAC, 3F", 11, "end", True)

# ---------- Cargas ----------
def small_breaker(x, y):
    """Interruptor compacto (altura 40) para derivaciones."""
    line(x, y, x, y + 10)
    c = 3
    line(x - c, y + 10 - c, x + c, y + 10 + c, 1.2)
    line(x - c, y + 10 + c, x + c, y + 10 - c, 1.2)
    line(x, y + 32, x - 10, y + 13, 1.4)
    line(x, y + 32, x, y + 40)
    return y + 40


def drop(x, tag_vfd, tag_m, ph="3~", out_reactor=None):
    dot(x, 600)
    yb = small_breaker(x, 600)
    line(x, yb, x, 648)
    y = vfd(x, 648, tag_vfd)
    if out_reactor:
        line(x, y, x, y + 8)
        y = coil(x, y + 8, 2, 6, core=True)
        text(x + 12, y - 6, out_reactor, 9, bold=True)
        line(x, y, x, 772)
    else:
        line(x, y, x, 772)
    motor(x, 790, tag_m, ph)


def dots(x):
    for dx in (-10, 0, 10):
        dot(x + dx, 700, 1.8)


def bracket(x1, x2, label, sub):
    y = 822
    line(x1 - 22, y, x1 - 22, y + 8, 1)
    line(x1 - 22, y + 8, x2 + 22, y + 8, 1)
    line(x2 + 22, y, x2 + 22, y + 8, 1)
    cx = (x1 + x2) / 2
    text(cx, y + 24, label, 11, "middle", True)
    text(cx, y + 37, sub, 9.5, "middle")


drop(310, "U01", "EX01")
drop(380, "U02", "EX02")
dots(440)
drop(500, "U14", "EX14")
bracket(310, 500, "14 EXTRACTORES 2 HP", "VARIADOR 3 HP C/U (U01–U14)")

drop(620, "U15", "CM01", out_reactor="LR2")
drop(690, "U16", "CM02", out_reactor="LR3")
dots(750)
drop(810, "U18", "CM04", out_reactor="LR5")
bracket(620, 810, "4 LÍNEAS DE COMEDEROS 1/2 HP", "VARIADOR 1 HP + REACTOR DE SALIDA")

drop(930, "U19", "BB01", "1~", out_reactor="LR6")
drop(1000, "U20", "BB02", "1~", out_reactor="LR7")
bracket(930, 1000, "2 BOMBAS 3/4 HP", "VARIADOR 1 HP + REACTOR DE SALIDA")

drop(1120, "U21", "SL01")
bracket(1120, 1120, "SILO 1 HP", "VARIADOR 1 HP")

# ---------- Cargas auxiliares ----------
XA = 1240
dot(XA, 600)
line(XA, 600, XA, 612)
breaker(XA, 612, "QA", ["PROTECCIONES DE CIRCUITOS", "AUXILIARES (EXISTENTES)"])
rect(1175, 704, 360, 132, 1.3)
line(XA, 692, XA, 704)
text(1185, 722, "CARGAS AUXILIARES DEL GALPÓN", 11, bold=True)
for i, s_ in enumerate(["•  WINCHE DE PRESIÓN ESTÁTICA (ENTRADAS DE TÚNEL)",
                        "•  CONTROLADOR DE CLIMA SKOV",
                        "•  ILUMINACIÓN INTERIOR (LUZ BLANCA / LUZ AZUL)",
                        "•  ILUMINACIÓN EXTERIOR",
                        "•  TOMACORRIENTES Y LUZ DEL CUARTO ELÉCTRICO",
                        "    VER NOTAS 6 Y 7"]):
    text(1185, 742 + i * 15, s_, 10)

# ---------- Tabla de operación ----------
TX, TY = 900, 80
text(TX, TY, "TABLA DE OPERACIÓN", 13, bold=True)
colw = [210, 95, 95, 95, 145]
hdr = ["MODO", "Q1", "Q2", "Q3", "REACTOR LR1"]
data = [["NORMAL", "CERRADO", "CERRADO", "ABIERTO", "EN SERVICIO"],
        ["BYPASS (EMERGENCIA)", "ABIERTO", "ABIERTO", "CERRADO", "AISLADO"]]
y = TY + 10
rh = 24
for r, row in enumerate([hdr] + data):
    x = TX
    for c, w in enumerate(colw):
        rect(x, y, w, rh, 1.0, "#e6e6e6" if r == 0 else "none")
        text(x + (8 if c == 0 else w / 2), y + 16, row[c], 10.5, "start" if c == 0 else "middle", r == 0)
        x += w
    y += rh

SY = 210
text(TX, SY, "SECUENCIA DE MANIOBRA A BYPASS", 13, bold=True)
steps = ["1.  ABRIR Q1 (SI NO SE DISPARÓ) Y LUEGO ABRIR Q2:",
         "     REACTOR AISLADO EN AMBOS LADOS.",
         "2.  CERRAR Q3 (BYPASS). LA VENTILACIÓN SE RESTABLECE.",
         "3.  SI Q3 DISPARA, LA FALLA NO ESTÁ EN EL REACTOR:",
         "     MANTENER Q3 ABIERTO Y LLAMAR AL ELECTRICISTA.",
         "4.  REPORTAR LA MANIOBRA A MANTENIMIENTO."]
for i, s in enumerate(steps):
    text(TX, SY + 22 + i * 17, s, 11)
text(TX, SY + 22 + 6 * 17 + 8, "RETORNO A NORMAL: ABRIR Q3 → CERRAR Q2 → CERRAR Q1.", 11, bold=True)

# ---------- Simbología ----------
LX, LY = 900, 372
rect(LX, LY, 640, 186, 1.0)
text(LX + 320, LY + 20, "SIMBOLOGÍA", 12, "middle", True)
line(LX, LY + 28, LX + 640, LY + 28, 1.0)


def leg(y, draw, label, col=0):
    draw(LX + 40 + col * 320, y)
    text(LX + 85 + col * 320, y + 28, label, 10)


def leg_brk(x, y):
    line(x, y + 6, x, y + 16)
    line(x - 3, y + 13, x + 3, y + 19, 1.2)
    line(x - 3, y + 19, x + 3, y + 13, 1.2)
    line(x, y + 44, x - 12, y + 20)
    line(x, y + 44, x, y + 52)


def leg_coil(x, y):
    line(x, y + 4, x, y + 10)
    coil(x, y + 10, 3, 7)
    line(x, y + 52, x, y + 56)


def leg_vfd(x, y):
    rect(x - 16, y + 10, 32, 34, 1.2)
    line(x - 16, y + 44, x + 16, y + 10, 1)
    text(x - 8, y + 23, "~", 12, "middle")
    text(x + 8, y + 40, "~", 12, "middle")


def leg_m(x, y):
    add(f'<circle cx="{x}" cy="{y + 27}" r="15" fill="none" stroke="#000" stroke-width="1.4"/>')
    text(x, y + 30, "M", 11, "middle", True)


def leg_al(x, y):
    line(x, y + 8, x, y + 20, 1.4)
    line(x, y + 20, x + 9, y + 34, 1.4)
    line(x, y + 34, x, y + 46, 1.4)


def leg_dash(x, y):
    line(x - 20, y + 27, x + 20, y + 27, 1.0, "6 4")


leg(LY + 30, leg_brk, "INTERRUPTOR AUTOMÁTICO")
leg(LY + 80, leg_coil, "REACTOR (INDUCTOR CON NÚCLEO)")
leg(LY + 130, leg_vfd, "VARIADOR DE FRECUENCIA")
leg(LY + 30, leg_m, "MOTOR", 1)
leg(LY + 80, leg_al, "CONTACTO AUXILIAR NA", 1)
leg(LY + 130, leg_dash, "ENCLAVAMIENTO / SEÑAL", 1)

# ---------- Notas ----------
NX, NY = 60, 920
text(NX, NY, "NOTAS", 12, bold=True)
notes = [
    "1.  DIAGRAMA DE UNA NAVE TÍPICA. APLICA A LAS 12 NAVES DE LA GRANJA.",
    "2.  Q1 (PRINCIPAL EXISTENTE) Y Q3 SON LOS INTERRUPTORES PRINCIPALES DE 175 A DE CADA CAMINO, CON ENCLAVAMIENTO MECÁNICO QUE IMPIDE",
    "     SU CIERRE SIMULTÁNEO. Q2 (175 A) AÍSLA LA SALIDA DEL REACTOR. TODOS TERASAKI TEMBREAK E250-SF O EQUIVALENTE APROBADO.",
    "3.  VERIFICAR LA PROTECCIÓN DEL ALIMENTADOR AGUAS ARRIBA (TRANSFORMADOR) Y EL ESPACIO EN TABLERO PARA Q2 Y Q3.",
    "4.  MANIOBRAR Q2 SOLO CON Q1 ABIERTO. LA OPERACIÓN EN BYPASS ES TEMPORAL HASTA LA REPARACIÓN DEL REACTOR.",
    "5.  CONEXIONES DE POTENCIA CON TERMINALES DE COMPRESIÓN COMPATIBLES CON LOS BORNES DE CADA EQUIPO, APRIETE SEGÚN FABRICANTE.",
    "6.  LAS CARGAS AUXILIARES ESTÁN CONECTADAS A LA BARRA PRINCIPAL, DESPUÉS DEL REACTOR (Q2 / Q3): OPERAN TANTO EN MODO NORMAL COMO EN BYPASS.",
    "7.  EL CONTROLADOR SKOV CUENTA CON BATERÍA DE RESPALDO Y SEÑALIZA LA ALARMA CON EL TABLERO DESENERGIZADO. VERIFICAR SU AUTONOMÍA EN EL",
    "     MANTENIMIENTO PREVENTIVO.",
    "8.  CADA VARIADOR CUENTA CON SU PROPIO INTERRUPTOR AUTOMÁTICO INDIVIDUAL (EXISTENTE), AGUAS ABAJO DE LA BARRA PRINCIPAL.",
]
for i, s in enumerate(notes):
    text(NX, NY + 20 + i * 15, s, 10)

# ---------- Cajetín ----------
import base64
LOGO = base64.b64encode(open("logo_acs.png", "rb").read()).decode()
CX, CY, CW, CH = 1047, 870, 500, 213
rect(CX, CY, CW, CH, 2.0)
line(CX, CY + 22, CX + CW, CY + 22, 1)
text(CX + 6, CY + 15, "REV.", 9, bold=True)
text(CX + 46, CY + 15, "FECHA", 9, bold=True)
text(CX + 126, CY + 15, "DESCRIPCIÓN", 9, bold=True)
line(CX + 40, CY, CX + 40, CY + 44, 0.8)
line(CX + 120, CY, CX + 120, CY + 44, 0.8)
text(CX + 6, CY + 37, "B", 10)
text(CX + 46, CY + 37, "10/12/2026", 10)
text(CX + 126, CY + 37, "DOS PRINCIPALES DE 175 A ENCLAVADOS; CARGAS AUXILIARES", 10)
line(CX, CY + 44, CX + CW, CY + 44, 1.4)

def cell(x, y, w, h, lab, val, vsize=11, vbold=False):
    rect(x, y, w, h, 0.8)
    text(x + 5, y + 11, lab, 8)
    text(x + 5, y + h - 7, val, vsize, bold=vbold)

rect(CX, CY + 44, 170, 80, 0.8)
add(f'<image x="{CX + 12}" y="{CY + 52}" width="146" height="58" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{LOGO}"/>')
cell(CX + 170, CY + 44, 330, 34, "CLIENTE", "POLLO CIBAO", 12, True)
cell(CX + 170, CY + 78, 330, 46, "PROYECTO", "GRANJA PALMILLA 3 – TABLERO DE AMBIENTE CONTROLADO", 11)
cell(CX, CY + 124, 500, 36, "TÍTULO", "DIAGRAMA UNIFILAR – BYPASS DE REACTOR DE LÍNEA", 14, True)
cell(CX, CY + 160, 155, 26, "DIBUJÓ", "ING. RICARDO MORALES", 10)
cell(CX + 155, CY + 160, 115, 26, "REVISÓ", "")
cell(CX + 270, CY + 160, 115, 26, "APROBÓ", "")
cell(CX + 385, CY + 160, 115, 26, "FECHA", "10/12/2026", 10)
cell(CX, CY + 186, 125, 27, "ESCALA", "S/E", 10)
cell(CX + 125, CY + 186, 125, 27, "HOJA", "1 DE 1", 10)
cell(CX + 250, CY + 186, 165, 27, "PLANO No.", "PC-P3-E-01", 12, True)
cell(CX + 415, CY + 186, 85, 27, "REV.", "B", 12, True)

add("</svg>")
svg = "\n".join(out)
open("/home/claude/unifilar/E-01.svg", "w").write(svg)
html = ("<!DOCTYPE html><html><head><meta charset='utf-8'><style>"
        "@page{size:420mm 297mm;margin:0}html,body{margin:0;padding:0}"
        "svg{width:420mm;height:297mm;display:block}</style></head><body>"
        + svg + "</body></html>")
open("/home/claude/unifilar/E-01.html", "w").write(html)
print("ok")
