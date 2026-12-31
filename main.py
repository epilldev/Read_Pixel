"""Conta os pixels de cada cor de uma imagem e tenta ler o texto dela com OCR.

Uso: python main.py [imagem]
Sem argumento, abre uma janela para escolher o arquivo.
"""

import shutil
import sys
from pathlib import Path

import pytesseract
from PIL import Image

TESSERACT_WINDOWS = Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")


def escolher_arquivo():
    import tkinter
    from tkinter import filedialog

    root = tkinter.Tk()
    root.withdraw()
    caminho = filedialog.askopenfilename(
        parent=root,
        title="Escolha uma imagem",
        filetypes=(("Imagens", "*.bmp *.png *.jpg *.jpeg"), ("Todos", "*.*")),
    )
    root.destroy()
    return caminho


def contar_cores(img):
    """Lista de (quantidade, (r, g, b)), da cor mais comum para a menos comum."""
    # Sem maxcolors, getcolors() devolve None em imagens com mais de 256 cores.
    cores = img.convert("RGB").getcolors(maxcolors=img.width * img.height)
    return sorted(cores, reverse=True)


def ler_texto(img):
    if not shutil.which("tesseract") and TESSERACT_WINDOWS.exists():
        pytesseract.pytesseract.tesseract_cmd = str(TESSERACT_WINDOWS)
    return pytesseract.image_to_string(img.convert("RGB")).strip()


def main():
    caminho = sys.argv[1] if len(sys.argv) > 1 else escolher_arquivo()
    if not caminho:
        sys.exit("Nenhuma imagem escolhida.")

    try:
        img = Image.open(Path(caminho).expanduser())
        img.load()
    except OSError as erro:
        sys.exit(f"Não foi possível abrir a imagem: {erro}")

    cores = contar_cores(img)
    print(f"{img.width} x {img.height} pixels, {len(cores)} cor(es)")
    for quantidade, (r, g, b) in cores[:20]:
        print(f"  #{r:02X}{g:02X}{b:02X}  {quantidade}")
    if len(cores) > 20:
        print(f"  ... e mais {len(cores) - 20}")

    try:
        print("\nTexto encontrado:", ler_texto(img) or "(nenhum)")
    except pytesseract.TesseractNotFoundError:
        sys.exit("\nTesseract não instalado: a leitura de texto foi ignorada. Veja o README.")


if __name__ == "__main__":
    main()
