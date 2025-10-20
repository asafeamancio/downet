import os
import subprocess

# Pasta de saída
OUTPUT_DIR = "downloads"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def baixar_youtube_mp3(url):
    print(f"🎵 Baixando áudio do YouTube: {url}")
    try:
        subprocess.run([
            "yt-dlp",
            "-x",  # Extrair áudio
            "--audio-format", "mp3",
            "--audio-quality", "192K",
            "--ffmpeg-location", r"C:\ffmpeg\bin",
            "-o", f"{OUTPUT_DIR}/%(title)s.%(ext)s",
            url
        ], check=True)
        print("✅ MP3 salvo!\n")
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro ao baixar MP3: {url} - {e}\n")

def baixar_instagram_mp4(url):
    print(f"🎥 Baixando vídeo do Instagram: {url}")
    try:
        subprocess.run([
            "yt-dlp",
            "-f", "bestvideo+bestaudio/best",
            "-o", f"{OUTPUT_DIR}/%(title)s.%(ext)s",
            url
        ], check=True)
        print("✅ Vídeo MP4 salvo!\n")
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro ao baixar vídeo: {url} - {e}\n")

def identificar_e_baixar(url):
    if "youtube.com" in url or "youtu.be" in url:
        baixar_youtube_mp3(url)
    elif "instagram.com" in url:
        baixar_instagram_mp4(url)
    else:
        print(f"⚠️ Link não reconhecido ou suportado: {url}\n")

# Ler os links do arquivo
with open("links.txt", "r", encoding="utf-8") as f:
    links = [line.strip() for line in f if line.strip()]

# Processar todos os links
for link in links:
    identificar_e_baixar(link)
