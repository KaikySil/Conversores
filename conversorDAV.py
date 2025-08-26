import os
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox
import customtkinter as ctk


ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


class DAVConverterApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Conversor DAV para MP4")
        self.geometry("500x300")

        self.dav_path = ""
        self.save_path = ""

        # Botões
        self.select_file_btn = ctk.CTkButton(self, text="Selecionar arquivo .DAV", command=self.select_dav_file)
        self.select_file_btn.pack(pady=20)

        self.select_output_btn = ctk.CTkButton(self, text="Selecionar local para salvar", command=self.select_output_path)
        self.select_output_btn.pack(pady=20)

        self.convert_btn = ctk.CTkButton(self, text="Converter", command=self.convert_video)
        self.convert_btn.pack(pady=20)

        self.status_label = ctk.CTkLabel(self, text="")
        self.status_label.pack(pady=10)


    def select_dav_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Arquivos DAV", "*.dav")])
        if file_path:
            self.dav_path = file_path
            self.status_label.configure(text=f"Arquivo selecionado:\n{os.path.basename(file_path)}")


    def select_output_path(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".mp4", filetypes=[("Arquivos MP4", "*.mp4")])
        if file_path:
            self.save_path = file_path
            self.status_label.configure(text=f"Salvar em:\n{file_path}")


    def convert_video(self):
        if not self.dav_path or not self.save_path:
            messagebox.showerror("Erro", "Selecione o arquivo e o local de destino primeiro.")
            return

        try:
            command = [
                "ffmpeg",
                "-i", self.dav_path,
                "-c:v", "copy",
                "-c:a", "aac",
                self.save_path
            ]
            subprocess.run(command, check=True)
            messagebox.showinfo("Sucesso", f"Arquivo convertido com sucesso!\nSalvo em:\n{self.save_path}")
        except subprocess.CalledProcessError as e:
            messagebox.showerror("Erro", f"Erro na conversão: {str(e)}")


if __name__ == "__main__":
    app = DAVConverterApp()
    app.mainloop()
