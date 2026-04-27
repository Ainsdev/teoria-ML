"""
Convierte todos los PDFs de ejercicios a Markdown.
Usa pdfplumber para texto nativo, o pytesseract+pdf2image para PDFs escaneados.
"""
import os
import sys
from pathlib import Path

BASE_DIR = Path(r"D:\descargas\Programacion\claude\teoria\teoria-ML\ejercicios")

def extract_with_pdfplumber(pdf_path: Path) -> str:
    import pdfplumber
    lines = []
    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages, start=1):
            text = page.extract_text()
            if text and text.strip():
                lines.append(f"<!-- Página {i} -->")
                lines.append(text.strip())
                lines.append("")
    return "\n".join(lines)

def extract_with_ocr(pdf_path: Path) -> str:
    """Fallback: OCR para PDFs escaneados."""
    try:
        from pdf2image import convert_from_path
        import pytesseract
    except ImportError:
        return "[OCR no disponible: instala pdf2image y pytesseract]"

    images = convert_from_path(str(pdf_path), dpi=200)
    lines = []
    for i, img in enumerate(images, start=1):
        text = pytesseract.image_to_string(img, lang="spa+eng")
        if text.strip():
            lines.append(f"<!-- Página {i} (OCR) -->")
            lines.append(text.strip())
            lines.append("")
    return "\n".join(lines)

def pdf_to_markdown(pdf_path: Path) -> str:
    """Extrae texto y genera Markdown con cabecera."""
    title = pdf_path.stem.replace("_", " ").replace("-", " ")
    folder = pdf_path.parent.name

    header = f"# {title}\n\n> **Archivo:** `{pdf_path.name}`  \n> **Carpeta:** `{folder}`\n\n---\n\n"

    # Intentar extracción nativa primero
    try:
        content = extract_with_pdfplumber(pdf_path)
    except Exception as e:
        content = f"[Error pdfplumber: {e}]"

    # Si no hay texto útil, intentar OCR
    if not content.strip() or len(content.strip()) < 50:
        print(f"  → Sin texto nativo, intentando OCR: {pdf_path.name}")
        content = extract_with_ocr(pdf_path)

    if not content.strip():
        content = "[No se pudo extraer texto de este PDF]"

    return header + content

def convert_all():
    pdfs = sorted(BASE_DIR.rglob("*.pdf"))
    if not pdfs:
        print("No se encontraron PDFs.")
        return

    print(f"Encontrados {len(pdfs)} PDFs. Convirtiendo...\n")
    ok, errors = 0, 0

    for pdf_path in pdfs:
        # Saltar el propio script si se guardó como pdf (no aplica, pero por si acaso)
        md_path = pdf_path.with_suffix(".md")
        print(f"[{ok+errors+1}/{len(pdfs)}] {pdf_path.relative_to(BASE_DIR)}")

        try:
            md_content = pdf_to_markdown(pdf_path)
            md_path.write_text(md_content, encoding="utf-8")
            size_kb = len(md_content) / 1024
            print(f"  [OK] Guardado: {md_path.name} ({size_kb:.1f} KB)")
            ok += 1
        except Exception as e:
            print(f"  [ERROR]: {e}")
            errors += 1

    print(f"\n{'='*50}")
    print(f"Completado: {ok} convertidos, {errors} errores.")
    print(f"Los archivos .md están en las mismas carpetas que los PDFs.")

if __name__ == "__main__":
    # Verificar dependencias
    try:
        import pdfplumber
    except ImportError:
        print("Instalando pdfplumber...")
        os.system(f"{sys.executable} -m pip install pdfplumber")

    convert_all()
