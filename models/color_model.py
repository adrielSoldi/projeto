# models/color_model.py
import cv2
import numpy as np

class ColorModel:

    def convert(self, img_bgr, to_space):
        to_space = to_space.upper()
        if to_space == 'RGB':
            b,g,r = cv2.split(img_bgr)
            return cv2.merge([b,g,r])
        if to_space == 'RGBA':
            if img_bgr.shape[2] == 4:
                return img_bgr
            b,g,r = cv2.split(img_bgr)
            a = np.full_like(b, 255)
            return cv2.merge([b,g,r,a])
        if to_space in ['GRAY','L']:
            gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
            return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
        if to_space == 'HSV':
            hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
            return cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
        if to_space == 'LAB':
            lab = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2Lab)
            return cv2.cvtColor(lab, cv2.COLOR_Lab2BGR)
        if to_space == 'CMYK':


            rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB).astype(float)/255.0
            k = 1 - np.max(rgb, axis=2)
            c = (1 - rgb[:,:,0] - k) / (1 - k + 1e-9)
            m = (1 - rgb[:,:,1] - k) / (1 - k + 1e-9)
            y = (1 - rgb[:,:,2] - k) / (1 - k + 1e-9)

            C = (c * 255).astype('uint8')
            M = (m * 255).astype('uint8')
            Y = (y * 255).astype('uint8')
            vis = cv2.merge([Y, M, C])
            return cv2.cvtColor(vis, cv2.COLOR_RGB2BGR)

        return img_bgr
