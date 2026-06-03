#!/usr/bin/env python3
"""Genera el reporte PDF del Proyecto 3 de ADA."""
from fpdf import FPDF
import subprocess, sys

# ── Ejecutar proyecto3.py y capturar salida ──────────────────────────────────
result = subprocess.run(
    [sys.executable, "-X", "utf8", "proyecto3.py"],
    capture_output=True, text=True, encoding="utf-8"
)
output = result.stdout

# ── Datos del reporte ────────────────────────────────────────────────────────
REPO_URL  = "https://github.com/DijanU/ada_p3"
VIDEO_URL = "[pendiente]"   # reemplazar al tener el link

ACTIVIDADES = [
    {
        "num": "1",
        "titulo": "MTF — Secuencia A",
        "respuesta": (
            "Lista inicial: [0, 1, 2, 3, 4]\n"
            "Secuencia: 0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1,2,3,4\n\n"
            "Los primeros 5 accesos cuestan 1+2+3+4+5 = 15.\n"
            "Despues de acceder al 4, la lista queda [4,3,2,1,0] y todos\n"
            "los accesos siguientes cuestan 5 (el elemento buscado siempre\n"
            "termina al final tras la rotacion inversa).\n\n"
            "15 accesos x costo 5 = 75\n"
            "Costo total: 15 + 75 = 90"
        ),
    },
    {
        "num": "2",
        "titulo": "MTF — Secuencia B",
        "respuesta": (
            "Lista inicial: [0, 1, 2, 3, 4]\n"
            "Secuencia: 4,3,2,1,0,1,2,3,4,3,2,1,0,1,2,3,4\n\n"
            "Primeros 5 accesos (ciclo inverso): 5+5+5+5+5 = 25.\n"
            "Despues la lista vuelve a [0,1,2,3,4] y los accesos\n"
            "1,2,3,4 cuestan 2+3+4+5 = 14 (se repite dos veces).\n\n"
            "Costo total: 25 + 14 + 14 + 14 = 67"
        ),
    },
    {
        "num": "3",
        "titulo": "Mejor caso MTF — 20 solicitudes",
        "respuesta": (
            "Secuencia optima: [0, 0, 0, ..., 0]  (el 0 repetido 20 veces)\n\n"
            "El elemento 0 empieza en la posicion 1 y, tras el primer\n"
            "acceso, MTF lo deja al frente (ya estaba). Todos los accesos\n"
            "cuestan 1 sin excepcion.\n\n"
            "Costo minimo por acceso = 1\n"
            "Costo total = 20 x 1 = 20\n\n"
            "Cualquier secuencia que siempre solicite el elemento en\n"
            "posicion 1 logra el mismo resultado."
        ),
    },
    {
        "num": "4",
        "titulo": "Peor caso MTF — 20 solicitudes",
        "respuesta": (
            "Secuencia: [4,3,2,1,0] repetido 4 veces\n\n"
            "Cada acceso siempre toma el elemento del fondo de la lista.\n"
            "Tras acceder al ultimo elemento, MTF lo mueve al frente y el\n"
            "siguiente elemento a pedir pasa a ocupar la ultima posicion.\n"
            "La lista rota de forma que cada solicitud cuesta exactamente 5.\n\n"
            "Costo maximo por acceso = 5  (longitud de la lista)\n"
            "Costo total = 20 x 5 = 100\n\n"
            "No existe secuencia que supere este valor, pues 5 es el\n"
            "maximo costo posible por acceso sobre una lista de 5 elementos."
        ),
    },
    {
        "num": "5",
        "titulo": "Repeticion de un mismo elemento",
        "respuesta": (
            "Secuencia '2' x 20:  costo total = 22\n"
            "  - 1er acceso: elemento en posicion 3 -> costo 3\n"
            "  - MTF mueve el 2 al frente -> [2, 0, 1, 3, 4]\n"
            "  - Accesos 2-20: costo 1 cada uno (19 x 1 = 19)\n"
            "  - Total: 3 + 19 = 22\n\n"
            "Secuencia '3' x 20:  costo total = 23\n"
            "  - 1er acceso: posicion 4 -> costo 4\n"
            "  - Accesos 2-20: costo 1  ->  4 + 19 = 23\n\n"
            "PATRON para elemento x repetido 20 veces:\n"
            "  total = posicion_inicial(x) + 19\n\n"
            "  Elem  Pos  Total\n"
            "   0     1    20\n"
            "   1     2    21\n"
            "   2     3    22\n"
            "   3     4    23\n"
            "   4     5    24\n\n"
            "Formula general para n repeticiones:  total = pos + (n - 1)"
        ),
    },
    {
        "num": "6",
        "titulo": "Algoritmo IMTF (Improved Move-to-Front)",
        "respuesta": (
            "Regla: tras acceder al elemento en posicion i, moverlo al frente\n"
            "SOLO SI aparece en los proximos i-1 elementos de la secuencia.\n\n"
            "Resultados comparativos:\n\n"
            "  Secuencia                       MTF   IMTF  Ahorro\n"
            "  Secuencia A ([0,1,2,3,4] x4)     90     60     30\n"
            "  Secuencia B                       67     52     15\n"
            "  Mejor caso MTF ([0] x 20)         20     20      0\n"
            "  Peor caso MTF ([4,3,2,1,0] x4)   100     60     40\n\n"
            "Analisis del peor caso de MTF con IMTF:\n"
            "  La secuencia [4,3,2,1,0,4,3,2,1,0,...] hace que cada\n"
            "  elemento nunca aparezca en su propia ventana de look-ahead\n"
            "  (el 4 pide 4 pasos hacia adelante y ve [3,2,1,0], donde\n"
            "  no esta el 4). IMTF nunca mueve ningun elemento; la lista\n"
            "  permanece [0,1,2,3,4] y los costos por ciclo son\n"
            "  5+4+3+2+1 = 15 en lugar de 5+5+5+5+5 = 25.\n"
            "  Total IMTF = 4 x 15 = 60  (vs MTF = 100)."
        ),
    },
]


# ── Clase PDF ────────────────────────────────────────────────────────────────
class Reporte(FPDF):
    def header(self):
        self.set_font("Helvetica", "B", 11)
        self.set_fill_color(30, 30, 30)
        self.set_text_color(255, 255, 255)
        self.cell(0, 8, "ADA 2026 - Proyecto No. 3", fill=True, new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(0, 0, 0)
        self.ln(2)

    def footer(self):
        self.set_y(-12)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 8, f"Pagina {self.page_no()}", align="C")


def safe(text):
    """Reemplaza caracteres fuera de latin-1 por ASCII equivalentes."""
    return (text
            .replace("—", "-")   # em dash
            .replace("–", "-")   # en dash
            .replace("’", "'")
            .replace("‘", "'")
            .replace("“", '"')
            .replace("”", '"')
            .encode("latin-1", errors="replace").decode("latin-1"))


def titulo_seccion(pdf, texto):
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_fill_color(220, 220, 220)
    pdf.cell(0, 7, safe(texto), fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)


def cuerpo(pdf, texto):
    pdf.set_font("Courier", size=8)
    pdf.set_text_color(30, 30, 30)
    pdf.multi_cell(0, 4.5, safe(texto))
    pdf.ln(2)


def label_valor(pdf, label, valor, color=(0, 100, 180)):
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*color)
    pdf.write(5, safe(f"{label}  "))
    pdf.set_font("Helvetica", size=9)
    pdf.set_text_color(0, 0, 0)
    pdf.write(5, safe(valor))
    pdf.ln(6)


# ── Construir PDF ────────────────────────────────────────────────────────────
pdf = Reporte()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()

# Encabezado principal
pdf.set_font("Helvetica", "B", 16)
pdf.set_text_color(0, 0, 0)
pdf.cell(0, 10, "Proyecto No. 3 - Move-to-Front y IMTF", align="C", new_x="LMARGIN", new_y="NEXT")
pdf.set_font("Helvetica", size=10)
pdf.cell(0, 6, "Analisis y Diseno de Algoritmos | Seccion 10 | Gabriel Brolo", align="C", new_x="LMARGIN", new_y="NEXT")
pdf.ln(4)

# Info de entrega
titulo_seccion(pdf, "Informacion de Entrega")
label_valor(pdf, "Repositorio:", REPO_URL)
label_valor(pdf, "Video:", VIDEO_URL)
pdf.ln(2)

# Descripcion general
titulo_seccion(pdf, "Descripcion")
cuerpo(pdf,
    "Se implementaron los algoritmos Move-to-Front (MTF) e Improved MTF (IMTF)\n"
    "sobre una lista auto-organizada con elementos [0, 1, 2, 3, 4].\n\n"
    "MTF: al acceder al elemento en posicion i (1-indexado), el costo es i\n"
    "y el elemento se mueve al frente.\n\n"
    "IMTF (Mohanty & Tripathy): igual que MTF pero el elemento solo se mueve\n"
    "al frente si aparece en los proximos i-1 elementos de la secuencia\n"
    "(look-ahead). Esto evita reorganizaciones innecesarias."
)

# Actividades
for act in ACTIVIDADES:
    titulo_seccion(pdf, f"Actividad {act['num']}: {act['titulo']}")
    cuerpo(pdf, act["respuesta"])

# Salida del programa
titulo_seccion(pdf, "Salida del programa (fragmento — Resumen Final)")
# Extraer solo el bloque de resumen final
marker = "Resumen Final"
idx = output.find(marker)
fragment = output[idx:].strip() if idx >= 0 else output[-3000:].strip()
fragment = fragment.encode("ascii", errors="replace").decode("ascii")
pdf.set_font("Courier", size=7)
pdf.set_fill_color(245, 245, 245)
pdf.multi_cell(0, 4, fragment[:4000], fill=True)

pdf.output("reporte_proyecto3.pdf")
print("Reporte generado: reporte_proyecto3.pdf")
