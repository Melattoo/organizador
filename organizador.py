import os
import shutil

# Caminho da pasta que você quer organizar
pasta_alvo = r"caminho\para\sua\pasta"

tipos_arquivos = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documentos": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx"],
    "Compactados": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Vídeos": [".mp4", ".mkv", ".avi", ".mov", ".wmv"],
    "Músicas": [".mp3", ".wav", ".aac", ".flac", ".ogg"],
    "Instaladores": [".exe", ".msi"],
    "Outros": []  # Caso não se encaixe em nenhuma categoria
}

def descobrir_categoria(extensao):
    for categoria, extensoes in tipos_arquivos.items():
        if extensao.lower() in extensoes:
            return categoria
    return "Outros"

for arquivo in os.listdir(pasta_alvo):
    caminho_arquivo = os.path.join(pasta_alvo, arquivo)

    if os.path.isdir(caminho_arquivo):
        continue

    _, extensao = os.path.splitext(arquivo)
    categoria = descobrir_categoria(extensao)

    pasta_destino = os.path.join(pasta_alvo, categoria)
    os.makedirs(pasta_destino, exist_ok=True)

    try:
        shutil.move(caminho_arquivo, pasta_destino)
        print(f"✅ {arquivo} → {categoria}")
    except Exception as e:
        print(f"⚠️ Erro ao mover {arquivo}: {e}")

print("\nOrganização concluída com sucesso!")
