# views/menu_bar.py
import tkinter as tk
from tkinter import Menu


class MenuBar(Menu):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.controller = None
        # Arquivo
        arquivo = Menu(self, tearoff=0)
        arquivo.add_command(label="Abrir...", command=self._dummy)
        arquivo.add_command(label="Salvar...", command=self._dummy)
        arquivo.add_separator()
        arquivo.add_command(label="Sair", command=self.master.quit)
        self.add_cascade(label="Arquivo", menu=arquivo)

        # Filtros
        filtros = Menu(self, tearoff=0)
        filtros.add_command(label="Equalizar Histograma", command=self._dummy)
        self.add_cascade(label="Filtros", menu=filtros)

        # Analise
        analise = Menu(self, tearoff=0)
        #analise.add_command(label="", command=self._dummy)
        self.add_cascade(label="Análise", menu=analise)

        # Sobre
        sobre = Menu(self, tearoff=0)
        sobre.add_command(label="Sobre PDI Studio", command=self._show_about)
        self.add_cascade(label="Sobre", menu=sobre)

        self.arquivo_menu = arquivo
        self.filtros_menu = filtros
        self.analise_menu = analise

    def set_view(self, view):
        self.view = view

    def set_controller(self, controller):
        self.controller = controller

        self.arquivo_menu.entryconfig("Abrir...", command=controller.open_image)
        self.arquivo_menu.entryconfig("Salvar...", command=controller.save_image)
        self.filtros_menu.entryconfig("Equalizar Histograma", command=controller.equalize_histogram)
        #self.analise_menu.entryconfig("Otsu", command=controller.apply_otsu)

    def _show_about(self):
        import tkinter.messagebox as mb
        mb.showinfo("Sobre", "PDI Studio\nProjeto de PDI - Implementação em Python\n")

    def _dummy(self):
        pass
