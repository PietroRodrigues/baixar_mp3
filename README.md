# BaixarMP3

Baixa vídeos e playlists do YouTube em MP3 320kbps, com organização automática por Artista/Álbum e gravação das tags ID3 (título, artista, álbum e capa).

<!-- MÍDIA:
- inserir GIF ou vídeo curto em docs/media/baixar-mp3-demo.gif mostrando a entrada de um link, a escolha de artista/álbum e a organização do arquivo resultante.
Depois de enviar os arquivos para docs/media/, remova somente os delimitadores HTML que envolvem a galeria abaixo para exibi-la.
-->
<!--
<p align="center">
  <img src="docs/media/baixar-mp3-demo.gif" alt="Demonstração do BaixarMP3" width="680">
</p>
-->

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

<!-- ARTEFATO: quando um executável validado estiver publicado, adicionar aqui o link para a GitHub Release (.exe). O repositório atualmente documenta a geração local com PyInstaller, mas não apresenta um asset de release verificado. -->

## Solução de problemas

Se o YouTube voltar a bloquear os downloads (erro 403 / bot check), atualize o yt-dlp:

```powershell
pip install -U yt-dlp
```

## Estrutura necessária para funcionar

Após clonar o repositório e posicionar o FFmpeg, a pasta deve ficar assim:

```
BaixarMP3/
├── baixar_mp3.py            # Script principal (já incluído no clone)
├── ffmpeg-7.1-full/
│   └── bin/
│       └── ffmpeg.exe       # FFmpeg baixado separadamente (obrigatório*)
└── Musicas/                 # Criada automaticamente na primeira execução
```

\* Se o FFmpeg estiver instalado no PATH do sistema (ex.: `winget install ffmpeg`), a pasta `ffmpeg-7.1-full/` é dispensada.

## Aviso legal

Use apenas para conteúdo próprio ou autorizado. Respeite os Termos de Serviço do YouTube e as leis de direitos autorais do seu país.
