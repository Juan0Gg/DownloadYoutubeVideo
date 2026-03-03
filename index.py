import yt_dlp

def descargar_video(url):
    ydl_opts = {
        'format': 'best',
        'outtmpl': '%(title)s.%(ext)s'
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            ydl.download([url])
        except Exception as e:
            print(f"❌ Error: {e}")

# Ejemplo de uso
url = input("🔗 Ingresa la URL del video: ").strip()
descargar_video(url)