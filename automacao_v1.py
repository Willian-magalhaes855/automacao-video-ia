import os
import asyncio
import edge_tts
from moviepy import ImageClip, AudioFileClip, TextClip, CompositeVideoClip

TEXTO = u"Meu primeiro projeto de automação com a IA de voz edge tts, ele deve durar exatamente 8 segundos ou um pouco mais!"
VOZ = "pt-BR-AntonioNeural"
AUDIO_TEMP = "audio_teste.mp3"
IMAGEM_FUNDO = "foto_nova.jpg"
VIDEO_FINAL = "resultado.mp4"

def criar_image_reserva(caminho):
    print("[*] Criando imagem de fundo automática...")
    img = Image.new('RGB', (1920, 1080), color = (73, 109, 137))
    img.save(caminho)
    print("[+] Imagem criada!")

async def gerar_audio(texto, arquivo_saida):
    print(f"[*] Gerando áudio: {arquivo_saida}...")
    communicate = edge_tts.Communicate(texto, VOZ)
    await communicate.save(arquivo_saida)
    print("[+] Áudio gerado!")

def criar_video(imagem, audio, saida):
    if not os.path.exists(imagem):
        criar_image_reserva(imagem)
    print(f"[*] Montando vídeo: {saida}...")
    audio_clip = AudioFileClip(audio)
    video_clip = ImageClip(imagem).with_duration(audio_clip.duration)
    txt_clip = TextClip(text=TEXTO, font_size=60, color='white', method='caption', size=(1600, None),text_align="center").with_position(('center',800)).with_duration(video_clip.duration)
    video_final = CompositeVideoClip([video_clip, txt_clip]).with_audio(audio_clip)
    video_final.write_videofile(saida, fps=24, codec="libx264", threads=4)
    print(f"[+] VÍDEO CONCLUÍDO: {saida}")

async def main():
    await gerar_audio(TEXTO, AUDIO_TEMP)
    criar_video(IMAGEM_FUNDO, AUDIO_TEMP, VIDEO_FINAL)

if __name__ == "__main__":
    asyncio.run(main())

