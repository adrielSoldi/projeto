# models/utils.py
import os
import datetime

def valid_image_extension(path):
    ext = os.path.splitext(path)[1].lower()
    return ext in ['.png','.jpg','.jpeg','.bmp','.tif','.tiff']

def timestamp():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
