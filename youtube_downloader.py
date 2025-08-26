import tkinter
from yt_dlp import YoutubeDL
from yt_dlp import list_extractors
from tkinter import filedialog, messagebox


"""
Primeiro: pip install yt_dlp
Segundo: instalar ffmpeg e fprobe -> https://www.gyan.dev/ffmpeg/builds/ffmpeg-git-essentials.7z
Terceiro: colocar no PATH -> Variaveis de Ambiente -> Em Variaveis do Sistema abre o Path e adiciona um novo e coloca o caminho do ffmpeg/bin
"""


urls = []
botao_arquivo = None


def processar_links():
    pasta = filedialog.askdirectory(title="Selecione a pasta de destino")
    if pasta:
        caminho = "/" + "%(title)s.%(ext)s"
        diretorio = pasta + caminho

        ydl_opts = {
            "format": "best",
            "outtmpl": diretorio,
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "wav",
                    "preferredquality": "192",
                }
            ],
        }

        with YoutubeDL(ydl_opts) as ydl:
            ydl.download(urls)
        janela.destroy()
    else:
        messagebox.showwarning("Aviso", "Nenhum diretório selecionado!")


def enviar_links(link, entrada):
    global botao_arquivo
    urls.append(link)

    ies = list_extractors()
    for url in urls:
        extractor = next((ie.ie_key() for ie in ies if ie.suitable(url) and ie.ie_key() != 'Generic'), None)

    if extractor:
        entrada.delete(0, tkinter.END)
        if botao_arquivo is None:
            botao_arquivo = tkinter.Button(
                janela, text="Escolher Pasta e Baixar", command=processar_links
            )
            botao_arquivo.pack(padx=10, pady=10)
    else:
        if urls != []:
            urls.remove(link)
        messagebox.showwarning("Aviso", "Link Inválido!")


janela = tkinter.Tk()
link = tkinter.StringVar()
entrada = tkinter.Entry(janela, textvariable=link)
entrada.pack(padx=10, pady=10)
tkinter.Button(
    janela, text="Enviar", command=lambda: enviar_links(link.get(), entrada)
).pack(padx=10, pady=10)

janela.title("Insira os links dos vídeos")
janela.geometry("200x150")
janela.mainloop()
