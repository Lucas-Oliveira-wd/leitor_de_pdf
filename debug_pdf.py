import pdfplumber
import os
import re
# --- CONFIGURAÇÃO ---
# Coloque aqui o nome exato do arquivo PDF que está falhando

nome_raw = r"G:\Meu Drive\aprendizado\concursos\eng.producao\provas_anteriores\2022\ELETRONUCLEAR-prova.pdf"

NOME_DO_PDF = nome_raw.replace("\\", "/")


def extrair_texto_bruto(caminho_pdf):
    texto_completo = ""

    if not os.path.exists(caminho_pdf):
        print(f"❌ Erro: O arquivo '{caminho_pdf}' não foi encontrado.")
        return None

    print(f"📂 Abrindo: {caminho_pdf}")

    try:
        with pdfplumber.open(caminho_pdf) as pdf:
            total = len(pdf.pages)
            print(f"📄 Total de páginas: {total}")

            for i, page in enumerate(pdf.pages):
                # Extração crua, exatamente como o server.py faz
                texto_pagina = page.extract_text()

                if texto_pagina:
                    texto_completo += texto_pagina + "\n"
                else:
                    texto_completo += f"\n[AVISO: Página {i + 1} retornou texto vazio]\n"

                print(f"⏳ Lendo página {i + 1}/{total}...", end="\r")

        print("\n✅ Leitura concluída.")
        return texto_completo

    except Exception as e:
        print(f"\n❌ Erro crítico ao ler o PDF: {e}")
        return None


if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    caminho_pdf = os.path.join(base_dir, NOME_DO_PDF)
    arquivo_saida = os.path.join(base_dir, "debug_output.txt")

    texto = extrair_texto_bruto(caminho_pdf)

    if texto:
        with open(arquivo_saida, "w", encoding="utf-8") as f:
            f.write(texto)
        print("-" * 50)
        print(f"💾 Texto salvo com sucesso em:\n{arquivo_saida}")
        print("-" * 50)
        print("👉 Abra este arquivo .txt, copie o conteúdo e me envie para análise.")