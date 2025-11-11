# models/threshold_model.py
import cv2
import numpy as np

class ThresholdModel:
    def global_threshold(self, img_bgr, thresh=127):
        gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
        _, th = cv2.threshold(gray, int(thresh), 255, cv2.THRESH_BINARY)
        return cv2.cvtColor(th, cv2.COLOR_GRAY2BGR)

    def otsu(self, img_bgr):
        gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
        _, th = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        return cv2.cvtColor(th, cv2.COLOR_GRAY2BGR)

    def adaptive(self, img_bgr, method='mean', block_size=11, c=2):
        gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
        if block_size % 2 == 0:
            block_size += 1
        if method == 'mean':
            th = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                       cv2.THRESH_BINARY, block_size, c)
        else:
            th = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                       cv2.THRESH_BINARY, block_size, c)
        return cv2.cvtColor(th, cv2.COLOR_GRAY2BGR)
