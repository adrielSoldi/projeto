# views/view.py
import tkinter as tk
from tkinter import ttk
from .image_panel import ImagePanel
from .menu_bar import MenuBar
from .control_panel import ControlPanel
from .histogram_canvas import HistogramCanvas
from PIL import ImageTk

class AppView(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("PDI Studio")
        self.geometry("1100x700")
        self.minsize(900,600)

        # Menu superior
        self.menubar = MenuBar(self)
        self.config(menu=self.menubar)

        # Layout: imagem + painel lateral
        self.columnconfigure(0, weight=3)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        # imagem  original e processada
        self.image_panel = ImagePanel(self)
        self.image_panel.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

        # control panel (sliders, botões, histórico)
        self.control_panel = ControlPanel(self)
        self.control_panel.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)

        # histogram canvas
        self.hist_canvas = HistogramCanvas(self)
        self.hist_canvas.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=5, pady=5)

        # controller
        self.controller = None

        self.menubar.set_view(self)

        self.control_panel.set_view(self)

    def set_controller(self, controller):
        self.controller = controller
        self.menubar.set_controller(controller)
        self.control_panel.set_controller(controller)
        self.image_panel.set_controller(controller)

    def update_images(self, pil_original, pil_processed):
        self.image_panel.update_images(pil_original, pil_processed)

    def update_history(self, history_list):
        self.control_panel.update_history(history_list)

    def update_histograms(self, processed_hist, original_hist=None):
        self.hist_canvas.update_histograms(processed_hist, original_hist)
