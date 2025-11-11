# models/model.py
import os
import numpy as np
import cv2
from PIL import Image, ImageCms
from .color_model import ColorModel
from .histogram_model import HistogramModel
from .threshold_model import ThresholdModel

class ImageModel:
    def __init__(self):
        self.original = None
        self.processed = None
        self.path = None
        self.history = []
        self.color_model = ColorModel()
        self.hist_model = HistogramModel()
        self.thresh_model = ThresholdModel()

    def load_image(self, path):

        img = cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_UNCHANGED)
        if img is None:
            raise IOError("Não foi possível abrir a imagem.")

        if img.ndim == 2:
            img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)

        self.original = img.copy()
        self.processed = img.copy()
        self.path = path
        self.history = [f"Load: {os.path.basename(path)}"]

    def save_image(self, path):
        if self.processed is None:
            raise IOError("Nenhuma imagem para salvar.")
        ext = os.path.splitext(path)[1]
        ok, buf = cv2.imencode(ext, self.processed)
        if not ok:
            raise IOError("Falha ao codificar imagem.")
        buf.tofile(path)
        self.history.append(f"Save: {os.path.basename(path)}")

    def reset(self):
        if self.original is not None:
            self.processed = self.original.copy()
            self.history.append("Reset")

    def get_display_images(self):

        def to_pil(img):
            if img is None: return None
            if img.ndim == 2:
                return Image.fromarray(img)
            if img.shape[2] == 4:
                b,g,r,a = cv2.split(img)
                rgba = cv2.merge([r,g,b,a])
                return Image.fromarray(rgba)
            b,g,r = cv2.split(img)
            rgb = cv2.merge([r,g,b])
            return Image.fromarray(rgb)
        from PIL import Image
        return to_pil(self.original), to_pil(self.processed)

    #Operacoes de PDI
    def apply_brightness_contrast(self, brightness=0, contrast=0):
        if self.original is None:
            return
        # aplica sempre sobre a imagem original, não cumulativo
        img = self.original.astype(np.int16)
        alpha = 1.0 + (contrast / 100.0)
        beta = int(brightness)
        img = cv2.convertScaleAbs(img * alpha + beta)
        self.processed = img
        self.history.append(f"Brightness {brightness} Contrast {contrast}")

    def equalize_histogram(self):
        if self.processed is None:
            return
        img = self.processed.copy()
        ycrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
        y, cr, cb = cv2.split(ycrcb)
        y_eq = cv2.equalizeHist(y)
        ycrcb_eq = cv2.merge([y_eq, cr, cb])
        img_eq = cv2.cvtColor(ycrcb_eq, cv2.COLOR_YCrCb2BGR)
        self.processed = img_eq
        self.history.append("EqualizeHistogram")

    def global_threshold(self, thresh=127):
        if self.processed is None:
            return
        gray = cv2.cvtColor(self.processed, cv2.COLOR_BGR2GRAY)
        _, th = cv2.threshold(gray, int(thresh), 255, cv2.THRESH_BINARY)
        self.processed = cv2.cvtColor(th, cv2.COLOR_GRAY2BGR)
        self.history.append(f"GlobalThreshold {thresh}")

    def otsu_threshold(self):
        if self.processed is None:
            return
        gray = cv2.cvtColor(self.processed, cv2.COLOR_BGR2GRAY)
        _, th = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        self.processed = cv2.cvtColor(th, cv2.COLOR_GRAY2BGR)
        self.history.append("OtsuThreshold")

    def adaptive_threshold(self, method='mean', block_size=11, c=2):
        if self.processed is None:
            return
        gray = cv2.cvtColor(self.processed, cv2.COLOR_BGR2GRAY)
        if block_size % 2 == 0:
            block_size += 1
        if method == 'mean':
            th = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                       cv2.THRESH_BINARY, block_size, c)
        else:
            th = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                       cv2.THRESH_BINARY, block_size, c)
        self.processed = cv2.cvtColor(th, cv2.COLOR_GRAY2BGR)
        self.history.append(f"AdaptiveThreshold {method} bs={block_size} c={c}")

    def multilevel_quantize(self, levels=4):
        if self.processed is None:
            return
        levels = int(max(2, min(16, levels)))
        img = self.processed.astype(np.float32) / 255.0
        quant = (np.floor(img * levels) / (levels - 1)) * 255.0
        quant = np.clip(quant, 0, 255).astype(np.uint8)
        self.processed = quant
        self.history.append(f"Quantize levels={levels}")

    def convert_color_space(self, to_space):
        # color_model
        if self.processed is None:
            return
        self.processed = self.color_model.convert(self.processed, to_space)
        self.history.append(f"ConvertColor {to_space}")
