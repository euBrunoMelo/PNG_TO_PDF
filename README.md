# PNG to PDF Converter & PDF Merger

Este projeto contém scripts Python para conversão de imagens PNG para PDF e união de múltiplos arquivos PDF.

## 📁 Arquivos do Projeto

- `PNGtoPDF.py` - Script para converter imagens PNG em PDF
- `unir_pdfs.py` - Script interativo para unir múltiplos PDFs
- `unir_pdfs_simples.py` - Script direto para unir PDFs
- `TABULEIRO_FINAL.png` - Imagem de exemplo
- `TABULEIRO_FINAL.pdf` - PDF gerado a partir da imagem

## 🚀 Scripts Disponíveis

### 1. PNG to PDF Converter (`PNGtoPDF.py`)

Converte uma imagem PNG em arquivo PDF usando a biblioteca PIL (Pillow).

**Funcionalidades:**
- Converte PNG para PDF mantendo a qualidade
- Salva o arquivo com o mesmo nome mas extensão .pdf
- Usa conversão RGB para compatibilidade com PDF

**Como usar:**
```bash
python PNGtoPDF.py
```

**Dependências:**
- PIL (Pillow)

### 2. PDF Merger - Versão Interativa (`unir_pdfs.py`)

Script interativo que permite unir múltiplos arquivos PDF através de entrada do usuário.

**Funcionalidades:**
- Interface interativa para adicionar arquivos PDF
- Validação de existência dos arquivos
- Escolha personalizada do nome do arquivo de saída
- Tratamento de erros

**Como usar:**
```bash
python unir_pdfs.py
```

**Fluxo de uso:**
1. Execute o script
2. Digite o nome de cada arquivo PDF que deseja unir
3. Digite 'fim' quando terminar
4. Escolha o nome do arquivo de saída
5. O script unirá todos os PDFs em um único arquivo

### 3. PDF Merger - Versão Simples (`unir_pdfs_simples.py`)

Script direto para unir PDFs, ideal para uso automatizado ou quando você já sabe quais arquivos quer unir.

**Funcionalidades:**
- Lista pré-definida de arquivos PDF
- Execução direta sem interação
- Ideal para automação

**Como usar:**
1. Edite o arquivo `unir_pdfs_simples.py`
2. Modifique a lista `arquivos_para_unir` com os nomes dos seus PDFs:
   ```python
   arquivos_para_unir = [
       "arquivo1.pdf",
       "arquivo2.pdf",
       "arquivo3.pdf",
   ]
   ```
3. Execute o script:
   ```bash
   python unir_pdfs_simples.py
   ```

## 📦 Instalação das Dependências

Execute os seguintes comandos para instalar as bibliotecas necessárias:

```bash
pip install Pillow
pip install PyPDF2
```

## 🔧 Requisitos

- Python 3.6+
- PIL (Pillow) - para conversão de imagens
- PyPDF2 - para manipulação de PDFs

## 📝 Exemplos de Uso

### Converter PNG para PDF
```bash
# Certifique-se de que o arquivo PNG está na mesma pasta
python PNGtoPDF.py
# Resultado: TABULEIRO_FINAL.pdf
```

### Unir PDFs (Interativo)
```bash
python unir_pdfs.py
# Siga as instruções na tela
```

### Unir PDFs (Direto)
```bash
# Edite o arquivo primeiro, depois execute:
python unir_pdfs_simples.py
```

## ⚠️ Observações Importantes

1. **Arquivos PNG**: Certifique-se de que o arquivo PNG está na mesma pasta do script
2. **Arquivos PDF**: Os arquivos PDF devem existir no diretório atual
3. **Nomes de arquivo**: Use nomes sem espaços ou caracteres especiais para evitar problemas
4. **Backup**: Sempre mantenha backup dos arquivos originais antes de processar

## 🐛 Solução de Problemas

### Erro: "ModuleNotFoundError"
```bash
pip install Pillow PyPDF2
```

### Erro: "File not found"
- Verifique se os arquivos estão na pasta correta
- Confirme se os nomes dos arquivos estão corretos (incluindo extensões)

### Erro: "Permission denied"
- Certifique-se de que os arquivos PDF não estão abertos em outro programa
- Verifique as permissões de escrita na pasta

## 📄 Licença

Este projeto é de uso livre para fins educacionais e pessoais.

## 👨‍💻 Autor

Scripts desenvolvidos para conversão e manipulação de arquivos PDF e PNG.
