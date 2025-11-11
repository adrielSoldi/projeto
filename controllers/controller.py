# controllers/controller.py
import os
from tkinter import filedialog, messagebox
import numpy as np
import cv2

from models.color_model import ColorModel
from models.histogram_model import HistogramModel
from models.threshold_model import ThresholdModel

class AppController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

        # liga eventos da view ao controller
        self.view.set_controller(self)
        self.color_model = ColorModel()
        self.hist_model = HistogramModel()
        self.thresh_model = ThresholdModel()

    # ---------- Métodos Principais ----------
    def open_image(self):
        path = filedialog.askopenfilename(filetypes=[("Images","*.png;*.jpg;*.bmp;*.jpeg;*.tif;*.tiff"),("All","*.*")])
        if not path:
            return
        try:
            self.model.load_image(path)
            self.view.update_images(*self.model.get_display_images())
            self.view.update_history(self.model.history)
            self.view.update_histograms(self.hist_model.compute_histograms(self.model.processed), self.hist_model.compute_histograms(self.model.original))
        except Exception as e:
            messagebox.showerror("Erro", str(e))

    def save_image(self):
        path = filedialog.asksaveasfilename(defaultextension=".png",filetypes=[("PNG","*.png"),("JPG","*.jpg"),("BMP","*.bmp")])
        if not path:
            return
        try:
            self.model.save_image(path)
            self.view.update_history(self.model.history)
        except Exception as e:
            messagebox.showerror("Erro ao salvar", str(e))

    def reset_image(self):
        self.model.reset()
        self.view.control_panel.reset_sliders()  # adicionaremos este método no painel
        self.view.update_images(*self.model.get_display_images())
        self.view.update_history(self.model.history)
        self.view.update_histograms(
            self.hist_model.compute_histograms(self.model.processed),
            self.hist_model.compute_histograms(self.model.original)
        )

    # ---------- Transformações ----------
    def apply_brightness_contrast(self, brightness, contrast):
        self.model.apply_brightness_contrast(brightness=brightness, contrast=contrast)
        self.view.update_images(*self.model.get_display_images())
        self.view.update_history(self.model.history)
        self.view.update_histograms(self.hist_model.compute_histograms(self.model.processed), None)

    def equalize_histogram(self):
        self.model.equalize_histogram()
        self.view.update_images(*self.model.get_display_images())
        self.view.update_history(self.model.history)
        self.view.update_histograms(self.hist_model.compute_histograms(self.model.processed), None)

    # ---------- Thresholding ----------
    def apply_global_threshold(self, thresh):
        self.model.global_threshold(thresh)
        self.view.update_images(*self.model.get_display_images())
        self.view.update_history(self.model.history)
        self.view.update_histograms(self.hist_model.compute_histograms(self.model.processed), None)

    def apply_otsu(self):
        self.model.otsu_threshold()
        self.view.update_images(*self.model.get_display_images())
        self.view.update_history(self.model.history)
        self.view.update_histograms(self.hist_model.compute_histograms(self.model.processed), None)

    def apply_adaptive(self, method, block_size, c):
        self.model.adaptive_threshold(method=method, block_size=block_size, c=c)
        self.view.update_images(*self.model.get_display_images())
        self.view.update_history(self.model.history)
        self.view.update_histograms(self.hist_model.compute_histograms(self.model.processed), None)

    def apply_multilevel_quantize(self, levels):
        self.model.multilevel_quantize(levels)
        self.view.update_images(*self.model.get_display_images())
        self.view.update_history(self.model.history)
        self.view.update_histograms(self.hist_model.compute_histograms(self.model.processed), None)

    # ---------- Cores ----------
    def convert_color(self, to_space):
        # usa o módulo de cor do model para converter a imagem processada
        self.model.convert_color_space(to_space)
        self.view.update_images(*self.model.get_display_images())
        self.view.update_history(self.model.history)
        self.view.update_histograms(self.hist_model.compute_histograms(self.model.processed), None)
