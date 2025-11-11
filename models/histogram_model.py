# models/histogram_model.py
import numpy as np
import cv2

class HistogramModel:
    def compute_histograms(self, img_bgr):

        if img_bgr is None:
            return None
        if img_bgr.ndim == 2:
            gray = img_bgr
        else:
            gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
        hist_gray = cv2.calcHist([gray], [0], None, [256], [0,256]).flatten()
        # canais B,G,R
        chans = cv2.split(img_bgr)
        hist_channels = [cv2.calcHist([c], [0], None, [256], [0,256]).flatten() for c in chans]
        return {'gray': hist_gray, 'channels': hist_channels}
