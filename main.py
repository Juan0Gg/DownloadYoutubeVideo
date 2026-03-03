from pytube import YouTube
import pytube

def descargar_video(url, ruta_salida='./'):
    try:
        yt = YouTube(url)
        print(f"Título: {yt.title}")
        print("Descargando...")
        
        # Selecciona el stream de mayor calidad disponible (progresivo y mp4)
        stream = yt.streams.filter(progressive=True, file_extension='mp4').order_by('resolution').desc().first()
        stream.download(output_path=ruta_salida)
        
        print("✅ Descarga completada.")
    except Exception as e:
        print("❌ Error al descargar el video:", e)

# URL del video
url_video = input("Ingresa la URL del video de YouTube: ")
descargar_video(url_video)
