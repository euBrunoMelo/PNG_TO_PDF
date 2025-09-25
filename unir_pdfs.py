from PyPDF2 import PdfMerger
from pathlib import Path
import os

def unir_pdfs(arquivos_pdf, arquivo_saida="pdf_unido.pdf"):
    """
    Une múltiplos arquivos PDF em um único arquivo.
    
    Args:
        arquivos_pdf (list): Lista com os caminhos dos arquivos PDF
        arquivo_saida (str): Nome do arquivo PDF de saída
    """
    merger = PdfMerger()
    
    try:
        # Adiciona cada PDF ao merger
        for pdf_path in arquivos_pdf:
            if os.path.exists(pdf_path):
                print(f"Adicionando: {pdf_path}")
                merger.append(pdf_path)
            else:
                print(f"Arquivo não encontrado: {pdf_path}")
        
        # Salva o PDF unido
        merger.write(arquivo_saida)
        merger.close()
        
        print(f"\nPDFs unidos com sucesso! Arquivo salvo como: {arquivo_saida}")
        
    except Exception as e:
        print(f"Erro ao unir PDFs: {e}")
        merger.close()

def main():
    print("=== UNIR PDFs ===")
    print("Digite os nomes dos arquivos PDF que deseja unir.")
    print("Digite 'fim' quando terminar de adicionar arquivos.\n")
    
    arquivos = []
    
    while True:
        arquivo = input("Nome do arquivo PDF (ou 'fim' para terminar): ").strip()
        
        if arquivo.lower() == 'fim':
            break
            
        if arquivo:
            # Adiciona extensão .pdf se não tiver
            if not arquivo.lower().endswith('.pdf'):
                arquivo += '.pdf'
            arquivos.append(arquivo)
    
    if not arquivos:
        print("Nenhum arquivo foi adicionado.")
        return
    
    # Pergunta o nome do arquivo de saída
    arquivo_saida = input(f"\nNome do arquivo de saída (padrão: pdf_unido.pdf): ").strip()
    if not arquivo_saida:
        arquivo_saida = "pdf_unido.pdf"
    elif not arquivo_saida.lower().endswith('.pdf'):
        arquivo_saida += '.pdf'
    
    print(f"\nUnindo {len(arquivos)} arquivo(s):")
    for arquivo in arquivos:
        print(f"  - {arquivo}")
    
    unir_pdfs(arquivos, arquivo_saida)

if __name__ == "__main__":
    main()
