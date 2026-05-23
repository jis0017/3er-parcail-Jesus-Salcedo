import pdfkit
import os
import sys

def convertir_html_a_pdf(entrada, salida):
    """
    Convierte un archivo HTML o una URL a PDF usando pdfkit y wkhtmltopdf.
    """
    try:
        # Verificar si wkhtmltopdf está instalado
        if not pdfkit.configuration().wkhtmltopdf:
            print("⚠️ No se encontró wkhtmltopdf. Instálalo antes de continuar.")
            print("Descarga: https://wkhtmltopdf.org/downloads.html")
            return

        # Detectar si es URL o archivo local
        if entrada.startswith("http://") or entrada.startswith("https://"):
            pdfkit.from_url(entrada, salida)
        elif os.path.isfile(entrada):
            pdfkit.from_file(entrada, salida)
        else:
            print(f"❌ No se encontró el archivo o URL inválida: {entrada}")
            return

        print(f"✅ Conversión completada: {salida}")

    except Exception as e:
        print(f"❌ Error en la conversión: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python html_a_pdf.py <archivo.html | URL> <salida.pdf>")
        sys.exit(1)

    entrada_html = sys.argv[1]
    salida_pdf = sys.argv[2]
    convertir_html_a_pdf(entrada_html, salida_pdf)
