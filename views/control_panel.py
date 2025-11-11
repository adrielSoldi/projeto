# views/control_panel.py
import tkinter as tk
from tkinter import ttk

class ControlPanel(tk.Frame):
    def __init__(self, master):
        super().__init__(master, bd=1, relief="groove")

        # Cria um Canvas para permitir rolagem para menores resu
        canvas = tk.Canvas(self, borderwidth=0, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=canvas.yview)
        self.scrollable_frame = tk.Frame(canvas)

        # vincula o scroll ao tamanho do frame
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # layout
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")


        f = self.scrollable_frame

        # Barra lateral
        tk.Label(f, text="Brilho").pack(anchor="w", padx=6, pady=(6,0))
        self.brightness = tk.Scale(f, from_=-100, to=100, orient="horizontal", length=200, command=self._on_bc_change)
        self.brightness.set(0)
        self.brightness.pack(anchor="w", padx=6)

        tk.Label(f, text="Contraste").pack(anchor="w", padx=6, pady=(6,0))
        self.contrast = tk.Scale(f, from_=-100, to=100, orient="horizontal", length=200, command=self._on_bc_change)
        self.contrast.set(0)
        self.contrast.pack(anchor="w", padx=6)

        tk.Label(f, text="Threshold global").pack(anchor="w", padx=6, pady=(8,0))
        self.thresh = tk.Scale(f, from_=0, to=255, orient="horizontal", length=200)
        self.thresh.set(127)
        self.thresh.pack(anchor="w", padx=6)
        tk.Button(f, text="Aplicar Threshold", command=self._apply_threshold).pack(anchor="w", padx=6, pady=4)
        tk.Button(f, text="Otsu", command=self._apply_otsu).pack(anchor="w", padx=6, pady=2)

        tk.Label(f, text="Threshold adaptativo").pack(anchor="w", padx=6, pady=(8,0))
        self.adapt_method = tk.StringVar(value="mean")
        tk.Radiobutton(f, text="Mean", variable=self.adapt_method, value="mean").pack(anchor="w", padx=6)
        tk.Radiobutton(f, text="Gaussian", variable=self.adapt_method, value="gaussian").pack(anchor="w", padx=6)
        tk.Label(f, text="Block size").pack(anchor="w", padx=6)
        self.blocksize = tk.Spinbox(f, from_=3, to=101, increment=2)
        self.blocksize.pack(anchor="w", padx=6)
        tk.Label(f, text="C").pack(anchor="w", padx=6)
        self.cparam = tk.Spinbox(f, from_=-50, to=50)
        self.cparam.pack(anchor="w", padx=6)
        tk.Button(f, text="Aplicar Adaptativo", command=self._apply_adaptive).pack(anchor="w", padx=6, pady=4)

        tk.Label(f, text="Quantização (n níveis)").pack(anchor="w", padx=6, pady=(8,0))
        self.quant_levels = tk.Spinbox(f, from_=2, to=16)
        self.quant_levels.pack(anchor="w", padx=6)
        tk.Button(f, text="Aplicar Quantização", command=self._apply_quant).pack(anchor="w", padx=6, pady=4)

        tk.Label(f, text="Histórico").pack(anchor="w", padx=6, pady=(8,0))
        self.history_box = tk.Listbox(f, height=8)
        self.history_box.pack(fill="both", expand=True, padx=6, pady=6)

        tk.Button(f, text="Reset", command=self._reset).pack(fill="x", padx=6, pady=(4,6))


        # suporte a rolagem com scroll do mouse
        self.bind_all("<MouseWheel>", lambda e: self._on_mousewheel(e, canvas))

        self.controller = None
        self.view = None

    def _on_mousewheel(self, event, canvas):
        # movimenta a barra ao rolar o mouse
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def set_view(self, view):
        self.view = view

    def set_controller(self, controller):
        self.controller = controller

    def _on_bc_change(self, _=None):
        if self.controller is None:
            return
        b = int(self.brightness.get())
        c = int(self.contrast.get())
        self.controller.apply_brightness_contrast(b, c)

    def _apply_threshold(self):
        if self.controller is None:
            return
        t = int(self.thresh.get())
        self.controller.apply_global_threshold(t)

    def _apply_otsu(self):
        if self.controller is None:
            return
        self.controller.apply_otsu()

    def _apply_adaptive(self):
        if self.controller is None:
            return
        method = self.adapt_method.get()
        bs = int(self.blocksize.get())
        c = int(self.cparam.get())
        self.controller.apply_adaptive(method, bs, c)

    def _apply_quant(self):
        if self.controller is None:
            return
        levels = int(self.quant_levels.get())
        self.controller.apply_multilevel_quantize(levels)

    def _reset(self):
        if self.controller is None:
            return
        self.controller.reset_image()

    def update_history(self, history_list):
        self.history_box.delete(0, "end")
        for item in history_list:
            self.history_box.insert("end", item)

    def reset_sliders(self):
        self.brightness.set(0)
        self.contrast.set(0)
        self.thresh.set(127)
