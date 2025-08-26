import subprocess
import os
import tkinter as tk
from tkinter import filedialog, messagebox


def escolher_arquivos():
    arquivos = filedialog.askopenfilenames(
        title="Selecione os arquivos AVI",
        filetypes=[("Vídeos AVI", "*.avi"), ("Todos os arquivos", "*.*")]
    )
    return arquivos


def escolher_pasta_destino():
    pasta = filedialog.askdirectory(title="Selecione a pasta de destino")
    return pasta


def converter_avi_para_mp4(arquivos, pasta_destino):
    for caminho_arquivo in arquivos:
        nome_arquivo = os.path.splitext(os.path.basename(caminho_arquivo))[0]
        arquivo_saida = os.path.join(pasta_destino, f"{nome_arquivo}_convertido.mp4")
        caminho_ffmpeg = r"C:/ffmpeg/bin/ffmpeg.exe"
        comando = [
            caminho_ffmpeg,
            "-i", caminho_arquivo,
            "-c:v", "libx264",
            "-crf", "23",
            "-preset", "medium",
            "-c:a", "aac",
            "-b:a", "192k",
            arquivo_saida
        ]

        try:
            subprocess.run(comando, check=True)
            print(f"Convertido: {arquivo_saida}")
        except subprocess.CalledProcessError as e:
            print(f"Erro ao converter {caminho_arquivo}: {e}")

    messagebox.showinfo("Sucesso", "Conversão concluída para todos os arquivos!")


def main():
    root = tk.Tk()
    root.withdraw()  # Esconde a janela principal

    arquivos = escolher_arquivos()
    if not arquivos:
        messagebox.showwarning("Aviso", "Nenhum arquivo selecionado.")
        return

    pasta = escolher_pasta_destino()
    if not pasta:
        messagebox.showwarning("Aviso", "Nenhuma pasta de destino selecionada.")
        return

    converter_avi_para_mp4(arquivos, pasta)

if __name__ == "__main__":
    main()
