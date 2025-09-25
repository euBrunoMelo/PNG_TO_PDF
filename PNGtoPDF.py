from PIL import Image
from pathlib import Path

# Caminho para a imagem PNG
image_path = Path("TABULEIRO_FINAL.png")  # certifique-se de que o arquivo esteja nesta pasta
image = Image.open(image_path)

# Converter e salvar como PDF
pdf_path = image_path.with_suffix(".pdf")
image.convert("RGB").save(pdf_path)

print(f"PDF salvo em: {pdf_path}")
