# BaixarMP3

Baixa vídeos e playlists do YouTube em MP3 320kbps, com organização automática por Artista/Álbum e gravação das tags ID3 (título, artista, álbum e capa).

## Funcionalidades

- Download de vídeos individuais ou playlists inteiras
- Conversão automática para MP3 320kbps via FFmpeg
- Organização das músicas em `Musicas/Artista/Album`
- Gravação de metadados ID3 (título, artista, álbum)
- Interface interativa via terminal

## Requisitos

- [Python 3.14](https://www.python.org/downloads/) ou superior (desenvolvido e testado com **3.14.6**)
- [FFmpeg](https://ffmpeg.org/download.html) — necessário para a conversão em MP3

O programa procura o FFmpeg automaticamente em `ffmpeg-7.1-full/bin`. Como essa pasta é grande (~400 MB) e não é versionada pelo Git, após clonar o projeto você pode:

1. Baixar o FFmpeg e renomear/posicionar a pasta como `ffmpeg-7.1-full/` ao lado do script; **ou**
2. Instalar o FFmpeg no PATH do sistema (ex.: `winget install ffmpeg`) — nesse caso a pasta local é dispensada

## Instalação

```powershell
# Criar ambiente virtual
python -m venv .venv

# Ativar (Windows PowerShell)
.venv\Scripts\Activate.ps1

# Instalar dependências
pip install yt-dlp

# Opcional — apenas se quiser gerar o .exe
pip install pyinstaller
```

> **Pacotes utilizados:** a única dependência de execução é o `yt-dlp` (testado com a versão `2026.8.19`). O `pyinstaller` (`6.22.2`) é necessário somente para compilar o executável.

## Uso

```powershell
python baixar_mp3.py
```

O programa pedirá:

1. **Link do vídeo** — URL do YouTube (vídeo ou playlist)
2. **Artista participante** — opcional (Enter para pular)
3. **Nome do álbum** — opcional (Enter para pular)

As músicas são salvas em:

| Entradas | Destino |
|---|---|
| Artista + Álbum | `Musicas/Artista/Album` |
| Só Artista | `Musicas/Artista` |
| Nenhum | `Musicas` |

Pressione `Ctrl+C` para encerrar.

## Gerar executável (.exe)

O projeto pode ser compilado com [PyInstaller](https://pyinstaller.org/):

```powershell
pip install pyinstaller
pyinstaller --onefile --name BaixarMP3 baixar_mp3.py
```

## Solução de problemas

Se o YouTube voltar a bloquear os downloads (erro 403 / bot check), atualize o yt-dlp:

```powershell
.venv\Scripts\python.exe -m pip install -U yt-dlp
```

## Estrutura do projeto

```
BaixarMP3/
├── baixar_mp3.py       # Código principal
├── ffmpeg-7.1-full/    # FFmpeg local (ignorado pelo Git)
├── Musicas/            # Músicas baixadas (ignorado pelo Git)
└── .venv/              # Ambiente virtual (ignorado pelo Git)
```

## Aviso legal

Use apenas para conteúdo próprio ou autorizado. Respeite os Termos de Serviço do YouTube e as leis de direitos autorais do seu país.
