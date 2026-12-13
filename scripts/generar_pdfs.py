"""Genera los PDF del corpus a partir de los manuales en Markdown.

Uso, desde la raíz del proyecto:
    python scripts/generar_pdfs.py

Lee data/documentos/fuentes/*.md y escribe un PDF por manual en data/documentos/.
"""

from pathlib import Path

import markdown
from fpdf import FPDF

RAIZ = Path(__file__).resolve().parent.parent
CARPETA_FUENTES = RAIZ / "data" / "documentos" / "fuentes"
CARPETA_PDF = RAIZ / "data" / "documentos"

# Las fuentes incluidas en fpdf2 no tienen estos caracteres.
REEMPLAZOS = {"—": "-", "−": "-", "“": '"', "”": '"'}


class ManualPDF(FPDF):
    """PDF con el código del manual y el número de página al pie."""

    def __init__(self, codigo: str) -> None:
        super().__init__(format="A4")
        self.codigo = codigo

    def footer(self) -> None:
        self.set_y(-15)
        self.set_font("Helvetica", size=8)
        self.cell(0, 10, f"{self.codigo} - Página {self.page_no()}", align="C")


def leer_codigo(texto: str) -> str:
    """Devuelve el código del manual, por ejemplo 'MAN-CLI-01'."""
    for linea in texto.splitlines():
        if linea.startswith("**Código:**"):
            return linea.replace("**Código:**", "").strip()
    raise ValueError("El manual no tiene una línea '**Código:**'")


def generar_pdf(ruta_fuente: Path) -> Path:
    """Convierte un manual a PDF y devuelve la ruta del archivo creado."""
    texto = ruta_fuente.read_text(encoding="utf-8")
    for original, reemplazo in REEMPLAZOS.items():
        texto = texto.replace(original, reemplazo)

    # nl2br no se usa: los saltos de línea del Markdown son sólo de edición.
    html = markdown.markdown(texto, extensions=["tables", "sane_lists"])

    pdf = ManualPDF(leer_codigo(texto))
    pdf.set_margins(left=22, top=20, right=22)
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    pdf.set_font("Helvetica", size=11)
    pdf.write_html(html, table_line_separators=True)

    ruta_pdf = CARPETA_PDF / f"{ruta_fuente.stem}.pdf"
    pdf.output(str(ruta_pdf))
    return ruta_pdf


def main() -> None:
    for ruta_fuente in sorted(CARPETA_FUENTES.glob("*.md")):
        ruta_pdf = generar_pdf(ruta_fuente)
        print(f"{ruta_fuente.name} -> {ruta_pdf.name}")


if __name__ == "__main__":
    main()
