# views/image_panel.py
import tkinter as tk
from tkinter import ttk
from PIL import ImageTk, Image

class ImagePanel(tk.Frame):
    def __init__(self, master):
        super().__init__(master, bd=1, relief="sunken")
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        self.orig_label = tk.Label(self, text="Original", anchor="center")
        self.orig_label.grid(row=0, column=0, sticky="nsew")
        self.proc_label = tk.Label(self, text="Processada", anchor="center")
        self.proc_label.grid(row=0, column=1, sticky="nsew")

        self.orig_canvas = tk.Label(self, bd=2, relief="ridge")
        self.orig_canvas.grid(row=1, column=0, sticky="nsew", padx=4, pady=4)
        self.proc_canvas = tk.Label(self, bd=2, relief="ridge")
        self.proc_canvas.grid(row=1, column=1, sticky="nsew", padx=4, pady=4)

        self.orig_imgtk = None
        self.proc_imgtk = None

        self.controller = None

    def set_controller(self, controller):
        self.controller = controller

    def update_images(self, pil_original, pil_processed):
        # Ajusta imagens ao tamanho dos quadros
        def fit(pil_img, max_w, max_h):
            if pil_img is None:
                return None
            w,h = pil_img.size
            scale = min(max_w/w, max_h/h, 1.0)
            new_size = (int(w*scale), int(h*scale))
            return pil_img.resize(new_size, Image.Resampling.LANCZOS)


        w = max(200, int(self.winfo_width()/2)-20)
        h = max(200, int(self.winfo_height()/1.5)-40)

        if pil_original is not None:
            img1 = fit(pil_original, w, h)
            self.orig_imgtk = ImageTk.PhotoImage(img1)
            self.orig_canvas.config(image=self.orig_imgtk)
        else:
            self.orig_canvas.config(image='', text='--')

        if pil_processed is not None:
            img2 = fit(pil_processed, w, h)
            self.proc_imgtk = ImageTk.PhotoImage(img2)
            self.proc_canvas.config(image=self.proc_imgtk)
        else:
            self.proc_canvas.config(image='', text='--')
