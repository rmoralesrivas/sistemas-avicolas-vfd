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


# ================= PC-P3-E-02: tres grupos con bypass por reactor =================

def small_breaker(x, y):
    line(x, y, x, y + 10)
    c = 3
    line(x - c, y + 10 - c, x + c, y + 10 + c, 1.2)
    line(x - c, y + 10 + c, x + c, y + 10 - c, 1.2)
    line(x, y + 32, x - 10, y + 13, 1.4)
    line(x, y + 32, x, y + 40)
    return y + 40


def brk(x, y, tag, lines, left=False, h=70):
    """Interruptor IEC de altura h, con etiquetas."""
    line(x, y, x, y + 18)
    c = 4
    line(x - c, y + 18 - c, x + c, y + 18 + c, 1.4)
    line(x - c, y + 18 + c, x + c, y + 18 - c, 1.4)
    line(x, y + h - 18, x - 15, y + 22)
    line(x, y + h - 18, x, y + h)
    if left:
        text(x - 22, y + 30, tag, 12, "end", True)
        for i, s in enumerate(lines):
            text(x - 22, y + 42 + 11 * i, s, 9, "end")
    else:
        text(x + 12, y + 30, tag, 12, bold=True)
        for i, s in enumerate(lines):
            text(x + 12, y + 42 + 11 * i, s, 9)
    return y + h


GB = 560   # barra de grupo
DB = 236   # barra de distribución


def drop(x, tag_vfd, tag_m, ph="3~", out_reactor=None):
    dot(x, GB)
    yb = small_breaker(x, GB)
    line(x, yb, x, GB + 46)
    y = vfd(x, GB + 46, tag_vfd)
    if out_reactor:
        line(x, y, x, y + 6)
        y = coil(x, y + 6, 2, 6, core=True)
        text(x + 12, y - 6, out_reactor, 9, bold=True)
    line(x, y, x, 712)
    motor(x, 730, tag_m, ph)


def dots(x, y=650):
    for dx in (-9, 0, 9):
        dot(x + dx, y, 1.8)


def bracket(x1, x2, label, sub, y=758):
    line(x1 - 20, y, x1 - 20, y + 7, 1)
    line(x1 - 20, y + 7, x2 + 20, y + 7, 1)
    line(x2 + 20, y, x2 + 20, y + 7, 1)
    cx = (x1 + x2) / 2
    text(cx, y + 22, label, 10.5, "middle", True)
    text(cx, y + 34, sub, 9, "middle")


# ---------- Acometida y principal ----------
XQ = 700
line(XQ, 50, XQ, 96)
add(f'<path d="M {XQ-6} 76 L {XQ} 88 L {XQ+6} 76 Z" fill="#000"/>')
text(XQ + 14, 60, "ACOMETIDA 240 VAC, 3F, 60 Hz", 11, bold=True)
text(XQ + 14, 73, "DESDE TRANSFORMADOR DE LA GRANJA", 10)
brk(XQ, 96, "Q0", ["INTERRUPTOR PRINCIPAL", "TERASAKI E250-SF (EXISTENTE)", "3P, In = 175 A"], left=True, h=80)
line(XQ, 176, XQ, DB)
dot(XQ, DB)
line(80, DB, 1500, DB, 4.0)
text(1500, DB - 8, "BARRA DE DISTRIBUCIÓN 240 VAC, 3F", 10.5, "end", True)

# ---------- Alarma ----------
AXc = 900
rect(AXc - 12, 92, 46, 70, 1.0, dash="4 3")
line(AXc + 11, 104, AXc + 11, 118, 1.4)
line(AXc + 11, 118, AXc + 19, 132, 1.4)
line(AXc + 11, 132, AXc + 11, 150, 1.4)
line(AXc + 11, 104, AXc + 60, 104, 1.2)
line(AXc + 11, 150, AXc + 60, 150, 1.2)
text(AXc + 11, 88, "AL", 9, "middle", True)
rect(AXc + 60, 88, 230, 78, 1.3)
text(AXc + 175, 110, "CONTROLADOR DE CLIMA SKOV", 11, "middle", True)
text(AXc + 175, 125, "ENTRADA DIGITAL DE ALARMA (CON BATERÍA)", 9.5, "middle")
text(AXc + 175, 145, "CONTACTOS AL EN PARALELO DE:", 8.5, "middle")
text(AXc + 175, 157, "Q0, Q11, Q13, Q21, Q23, Q31, Q33", 8.5, "middle", True)

# ---------- Simbología (arriba a la izquierda) ----------
LX, LY = 60, 56
rect(LX, LY, 470, 150, 1.0)
text(LX + 235, LY + 16, "SIMBOLOGÍA", 11, "middle", True)
line(LX, LY + 22, LX + 470, LY + 22, 1.0)


def leg_brk(x, y):
    line(x, y + 4, x, y + 12)
    line(x - 3, y + 9, x + 3, y + 15, 1.2)
    line(x - 3, y + 15, x + 3, y + 9, 1.2)
    line(x, y + 36, x - 10, y + 16)
    line(x, y + 36, x, y + 42)


def leg_coil(x, y):
    line(x, y + 2, x, y + 6)
    coil(x, y + 6, 3, 6)
    line(x, y + 42, x, y + 44)


def leg_vfd(x, y):
    rect(x - 14, y + 6, 28, 30, 1.2)
    line(x - 14, y + 36, x + 14, y + 6, 1)
    text(x - 7, y + 18, "~", 11, "middle")
    text(x + 7, y + 33, "~", 11, "middle")


def leg_m(x, y):
    add(f'<circle cx="{x}" cy="{y + 21}" r="13" fill="none" stroke="#000" stroke-width="1.4"/>')
    text(x, y + 25, "M", 10, "middle", True)


def leg_al(x, y):
    line(x, y + 4, x, y + 14, 1.4)
    line(x, y + 14, x + 8, y + 27, 1.4)
    line(x, y + 27, x, y + 40, 1.4)


def leg_dash(x, y):
    line(x - 18, y + 21, x + 18, y + 21, 1.0, "6 4")


items = [(leg_brk, "INTERRUPTOR AUTOMÁTICO"), (leg_coil, "REACTOR"), (leg_vfd, "VARIADOR DE FRECUENCIA"),
         (leg_m, "MOTOR"), (leg_al, "CONTACTO AUXILIAR NA"), (leg_dash, "ENCLAVAMIENTO / SEÑAL")]
for i, (fn, lab) in enumerate(items):
    col, row = i // 2, i % 2
    x0 = LX + 30 + col * 157
    y0 = LY + 30 + row * 58
    fn(x0, y0)
    text(x0 + 26, y0 + 25, lab, 8.5)


# ---------- Módulo de grupo ----------
def grupo(n, xr, xb, reactor, rlab, ibrk, x_bus0, x_bus1, titulo):
    # derivaciones desde la barra de distribución
    dot(xr, DB)
    dot(xb, DB)
    line(xr, DB, xr, 256)
    line(xb, DB, xb, 256)
    brk(xr, 256, f"Q{n}1", ["ENTRADA REACTOR", f"3P, In = {ibrk} A", "N. CERRADO"], left=True)
    brk(xb, 256, f"Q{n}3", ["BYPASS", f"3P, In = {ibrk} A", "N. ABIERTO"], left=False)
    # enclavamiento
    line(xr - 7, 300, xb - 7, 300, 1.0, "6 4")
    # reactor
    line(xr, 326, xr, 346)
    ye = coil(xr, 346, 3, 8)
    text(xr + 14, 360, f"LR{n}", 12, bold=True)
    text(xr + 14, 372, reactor, 9)
    text(xr + 14, 383, rlab, 9)
    line(xr, ye, xr, 418)
    brk(xr, 418, f"Q{n}2", ["SALIDA REACTOR", f"3P, In = {ibrk} A", "N. CERRADO"], left=False)
    line(xr, 488, xr, GB)
    line(xb, 326, xb, GB)
    dot(xr, GB)
    dot(xb, GB)
    line(x_bus0, GB, x_bus1, GB, 3.5)
    text(x_bus0 + 2, GB - 8, titulo, 9.5, bold=True)


# Grupo 1: extractores 1-7
grupo(1, 170, 300, "TCI KDRD22H", "47 A, 5 % Z", 50, 70, 470, "BARRA GRUPO 1")
drop(120, "U01", "EX01")
drop(200, "U02", "EX02")
dots(275)
drop(350, "U07", "EX07")
bracket(120, 350, "GRUPO 1: EXTRACTORES 1 A 7 (2 HP)", "VARIADOR 3 HP C/U")

# Grupo 2: extractores 8-14
grupo(2, 610, 740, "TCI KDRD22H", "47 A, 5 % Z", 50, 510, 910, "BARRA GRUPO 2")
drop(560, "U08", "EX08")
drop(640, "U09", "EX09")
dots(715)
drop(790, "U14", "EX14")
bracket(560, 790, "GRUPO 2: EXTRACTORES 8 A 14 (2 HP)", "VARIADOR 3 HP C/U")

# Grupo 3: comederos, bombas, silo y auxiliares
grupo(3, 1050, 1180, "TCI KDRB26H", "26 A, 5 % Z", 40, 950, 1530, "BARRA GRUPO 3")
drop(965, "U15", "CM01", out_reactor="LR4")
drop(1028, "U16", "CM02", out_reactor="LR5")
dots(1079)
drop(1130, "U18", "CM04", out_reactor="LR7")
drop(1200, "U19", "BB01", "1~", out_reactor="LR8")
drop(1268, "U20", "BB02", "1~", out_reactor="LR9")
drop(1345, "U21", "SL01")
bracket(965, 1130, "4 COMEDEROS 1/2 HP", "VAR. 1 HP + REACT. SALIDA")
bracket(1200, 1268, "2 BOMBAS 3/4 HP", "VAR. 1 HP + REACT. SALIDA")
bracket(1345, 1345, "SILO 1 HP", "VAR. 1 HP")
# auxiliares
XA = 1462
dot(XA, GB)
line(XA, GB, XA, GB + 6)
brk(XA, GB + 6, "QA", ["AUXILIARES", "(EXISTENTES)"], h=60)
rect(1408, 640, 135, 112, 1.2)
text(1413, 655, "CARGAS AUXILIARES", 9.5, bold=True)
for i, s_ in enumerate(["WINCHE PRESIÓN ESTÁTICA", "CONTROLADOR SKOV", "ILUM. INTERIOR (BLANCA/AZUL)",
                        "ILUMINACIÓN EXTERIOR", "TOMAS Y LUZ CUARTO ELÉCT."]):
    text(1413, 671 + i * 15, "• " + s_, 8.5)
line(XA, GB + 66, XA, 640)

# ---------- Tabla de operación (abajo a la izquierda) ----------
TX, TY = 60, 840
text(TX, TY, "TABLA DE OPERACIÓN POR GRUPO (n = 1, 2, 3)", 12, bold=True)
colw = [170, 85, 85, 85, 120]
hdr = ["MODO", "Qn1", "Qn2", "Qn3", "REACTOR LRn"]
data = [["NORMAL", "CERRADO", "CERRADO", "ABIERTO", "EN SERVICIO"],
        ["BYPASS (EMERGENCIA)", "ABIERTO", "ABIERTO", "CERRADO", "AISLADO"]]
y = TY + 8
rh = 22
for r, row in enumerate([hdr] + data):
    x = TX
    for c, w in enumerate(colw):
        rect(x, y, w, rh, 1.0, "#e6e6e6" if r == 0 else "none")
        text(x + (7 if c == 0 else w / 2), y + 15, row[c], 10, "start" if c == 0 else "middle", r == 0)
        x += w
    y += rh

SX, SY = 640, 840
text(SX, SY, "SECUENCIA DE MANIOBRA A BYPASS (GRUPO n)", 12, bold=True)
steps = ["1.  ABRIR Qn1 (SI NO SE DISPARÓ) Y LUEGO Qn2.",
         "2.  CERRAR Qn3. EL GRUPO RECUPERA LA ALIMENTACIÓN.",
         "3.  SI Qn3 DISPARA, LA FALLA NO ESTÁ EN EL REACTOR:",
         "     MANTENERLO ABIERTO Y LLAMAR AL ELECTRICISTA.",
         "RETORNO: ABRIR Qn3 → CERRAR Qn2 → CERRAR Qn1."]
for i, s_ in enumerate(steps):
    text(SX, SY + 20 + i * 15, s_, 10, bold=(i == 4))

# ---------- Notas ----------
NX, NY = 60, 960
text(NX, NY, "NOTAS", 12, bold=True)
notes = [
    "1.  DIAGRAMA DE UNA NAVE TÍPICA. APLICA A LAS 12 NAVES DE LA GRANJA.",
    "2.  Q0 SE MANTIENE COMO INTERRUPTOR PRINCIPAL (175 A). CADA GRUPO TIENE SU REACTOR CON BYPASS: Qn1 Y Qn3 CON ENCLAVAMIENTO MECÁNICO,",
    "     Qn2 AÍSLA LA SALIDA DEL REACTOR. CAPACIDADES DE Qn Y REACTORES SUJETAS AL LEVANTAMIENTO DE CARGAS.",
]
for i, s_ in enumerate(notes):
    text(NX, NY + 20 + i * 15, s_, 10)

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
text(CX + 6, CY + 37, "A", 10)
text(CX + 46, CY + 37, "10/12/2026", 10)
text(CX + 126, CY + 37, "EMISIÓN PARA REVISIÓN", 10)
line(CX, CY + 44, CX + CW, CY + 44, 1.4)


def cell(x, y, w, h, lab, val, vsize=11, vbold=False):
    rect(x, y, w, h, 0.8)
    text(x + 5, y + 11, lab, 8)
    text(x + 5, y + h - 7, val, vsize, bold=vbold)


rect(CX, CY + 44, 170, 80, 0.8)
add(f'<image x="{CX + 12}" y="{CY + 52}" width="146" height="58" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{LOGO}"/>')
cell(CX + 170, CY + 44, 330, 34, "CLIENTE", "POLLO CIBAO", 12, True)
cell(CX + 170, CY + 78, 330, 46, "PROYECTO", "GRANJA PALMILLA 3 – TABLERO DE AMBIENTE CONTROLADO", 11)
cell(CX, CY + 124, 500, 36, "TÍTULO", "DIAGRAMA UNIFILAR – SECTORIZACIÓN EN TRES REACTORES CON BYPASS", 12.5, True)
cell(CX, CY + 160, 155, 26, "DIBUJÓ", "ING. RICARDO MORALES", 10)
cell(CX + 155, CY + 160, 115, 26, "REVISÓ", "")
cell(CX + 270, CY + 160, 115, 26, "APROBÓ", "")
cell(CX + 385, CY + 160, 115, 26, "FECHA", "10/12/2026", 10)
cell(CX, CY + 186, 125, 27, "ESCALA", "S/E", 10)
cell(CX + 125, CY + 186, 125, 27, "HOJA", "1 DE 1", 10)
cell(CX + 250, CY + 186, 165, 27, "PLANO No.", "PC-P3-E-02", 12, True)
cell(CX + 415, CY + 186, 85, 27, "REV.", "A", 12, True)

add("</svg>")
svg = "\n".join(out)
open("/home/claude/unifilar/E-02.svg", "w").write(svg)
html = ("<!DOCTYPE html><html><head><meta charset='utf-8'><style>"
        "@page{size:420mm 297mm;margin:0}html,body{margin:0;padding:0}"
        "svg{width:420mm;height:297mm;display:block}</style></head><body>"
        + svg + "</body></html>")
open("/home/claude/unifilar/E-02.html", "w").write(html)
print("ok")
