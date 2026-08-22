import os
import sys
import yt_dlp
from yt_dlp.postprocessor.common import PostProcessor
from yt_dlp.utils import sanitize_filename

# Diretório base: pasta do .exe quando compilado, senão pasta do script
if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(os.path.abspath(sys.executable))
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Pasta de destino das músicas
MUSICAS_DIR = os.path.join(BASE_DIR, "Musicas")


def _localizar_ffmpeg():
    """Procura o ffmpeg: pasta local ao lado do programa, embutido no .exe, ou PATH."""
    candidatos = [os.path.join(BASE_DIR, "ffmpeg-7.1-full", "bin")]
    if getattr(sys, 'frozen', False):
        candidatos.insert(0, sys._MEIPASS)
    for pasta in candidatos:
        if os.path.isfile(os.path.join(pasta, "ffmpeg.exe")):
            return pasta
    return None


# Pasta do ffmpeg local
FFMPEG_DIR = _localizar_ffmpeg()

# Se um dia o YouTube voltar a bloquear (erro 403/bot check), atualize o yt-dlp:
#   .venv\Scripts\python.exe -m pip install -U yt-dlp
os.makedirs(MUSICAS_DIR, exist_ok=True)


def _opts_base():
    opts = {
        'format': 'bestaudio/best',
        'noplaylist': False,
        'ignoreerrors': True,
    }
    if FFMPEG_DIR:
        opts['ffmpeg_location'] = FFMPEG_DIR
    return opts


def montar_opts_download(destino):
    opts = _opts_base()
    opts['outtmpl'] = os.path.join(destino, '%(title)s.%(ext)s')
    # Converte direto para MP3 320k e grava as tags ID3 (título, artista etc.)
    opts['postprocessors'] = [
        {'key': 'FFmpegExtractAudio', 'preferredcodec': 'mp3', 'preferredquality': '320'},
        {'key': 'FFmpegMetadata'},
    ]
    return opts


class TagsArtistaAlbumPP(PostProcessor):
    """Injeta artista/álbum no info antes da gravação das tags ID3."""

    def __init__(self, artista='', album=''):
        PostProcessor.__init__(self, None)
        self.artista = artista
        self.album = album

    def run(self, info):
        if self.artista:
            info['artist'] = self.artista
        if self.album:
            info['album'] = self.album
        return [], info


def obter_info(link):
    """Extrai metadados rapidamente para decidir o destino antes de baixar."""
    opts = _opts_base()
    opts.update({'quiet': True, 'no_warnings': True, 'extract_flat': True})
    with yt_dlp.YoutubeDL(opts) as ydl:
        return ydl.extract_info(link, download=False)


def _nome_pasta(nome):
    """Remove caracteres inválidos para nomes de pasta no Windows."""
    return sanitize_filename(nome, restricted=False).strip(' .')


def montar_destino(artista, album):
    """Monta o caminho de destino: Musicas/Artista/Album (com fallbacks).

    - Artista + Álbum -> Musicas/Artista/Album
    - Só Artista      -> Musicas/Artista
    - Sem Artista     -> Musicas
    """
    destino = MUSICAS_DIR
    if artista:
        destino = os.path.join(destino, _nome_pasta(artista))
        if album:
            destino = os.path.join(destino, _nome_pasta(album))
    return destino


def baixar(link, artista='', album=''):
    info = obter_info(link)

    if info is None:
        print("Link inválido, vídeo indisponível ou privado.")
        return

    if info.get('_type') == 'playlist' or 'entries' in info:
        entradas = [e for e in (info.get('entries') or []) if e]
        print(f"Playlist detectada: {info.get('title', 'Sem título')} ({len(entradas)} vídeos)")
    else:
        print(f"Vídeo detectado: {info.get('title', 'Sem título')}")

    destino = montar_destino(artista, album)
    os.makedirs(destino, exist_ok=True)

    print("Baixando...")
    with yt_dlp.YoutubeDL(montar_opts_download(destino)) as ydl:
        if artista or album:
            ydl.add_post_processor(TagsArtistaAlbumPP(artista, album), when='pre_process')
        ydl.download([link])

    print(f"\nDownload concluído!")
    print(f"Salvo em: {destino}")


def main():
    while True:
        try:
            link = input("\nLink do vídeo: ").strip().strip('"').strip("'")
            if not link:
                continue
            artista = input("Artista participante (Enter para pular): ").strip()
            album = input("Nome do álbum (Enter para pular): ").strip()
            baixar(link, artista, album)
        except (KeyboardInterrupt, EOFError):
            print("\nEncerrado.")
            break
        except Exception as e:
            print(f"Erro: {e}")


if __name__ == '__main__':
    main()
