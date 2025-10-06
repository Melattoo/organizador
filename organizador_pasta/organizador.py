import os
import shutil

# Caminho da pasta que você quer organizar
pasta_downloads = r"/home/melatto/Documentos/organizador"

tipos_arquivos = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documentos": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx"],
    "Compactados": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Vídeos": [".mp4", ".mkv", ".avi", ".mov", ".wmv"],
    "Músicas": [".mp3", ".wav", ".aac", ".flac", ".ogg"],
    "Instaladores": [".exe", ".msi"],
    "Outros": []  # Caso não se encaixe em nenhuma categoria
}

# Função para descobrir a categoria do arquivo
def descobrir_categoria(extensao):
    for categoria, extensoes in tipos_arquivos.items():
        if extensao.lower() in extensoes:
            return categoria
    return "Outros"

# Percorre todos os arquivos da pasta
for arquivo in os.listdir(pasta_downloads):
    caminho_arquivo = os.path.join(pasta_downloads, arquivo)

    # Ignora se for uma pasta
    if os.path.isdir(caminho_arquivo):
        continue

    # Pega a extensão do arquivo
    _, extensao = os.path.splitext(arquivo)
    categoria = descobrir_categoria(extensao)

    # Cria a pasta de destino, se não existir
    pasta_destino = os.path.join(pasta_downloads, categoria)
    os.makedirs(pasta_destino, exist_ok=True)

    # Move o arquivo
    try:
        shutil.move(caminho_arquivo, pasta_destino)
        print(f"✅ {arquivo} → {categoria}")
    except Exception as e:
        print(f"⚠️ Erro ao mover {arquivo}: {e}")

print("\nOrganização concluída com sucesso!")
