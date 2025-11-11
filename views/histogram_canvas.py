# views/histogram_canvas.py
import tkinter as tk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

class HistogramCanvas(tk.Frame):
    def __init__(self, master):
        super().__init__(master, bd=1, relief="ridge", height=200)
        self.figure = Figure(figsize=(8,2.2), dpi=100)
        self.ax = self.figure.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

    def update_histograms(self, processed_hist, original_hist=None):
        self.ax.clear()
        if processed_hist is None:
            self.canvas.draw()
            return

        x = np.arange(256)

        # canais OpenCV: [B, G, R]
        chans = processed_hist.get('channels')
        gray = processed_hist.get('gray')

        if chans is not None:
            # plotando com cores explícitas
            self.ax.plot(x, chans[2], label='R (proc)', color='red')   # canal R -> vermelho
            self.ax.plot(x, chans[1], label='G (proc)', color='green') # canal G -> verde
            self.ax.plot(x, chans[0], label='B (proc)', color='blue')  # canal B -> azul

        if gray is not None:
            self.ax.plot(x, gray, label='Gray (proc)', linestyle='--', color='black')


        if original_hist is not None:
            och = original_hist.get('channels')
            og = original_hist.get('gray')
            if och is not None:
                self.ax.plot(x, och[2], label='R (orig)', linestyle=':', color='red', alpha=0.5)
                self.ax.plot(x, och[1], label='G (orig)', linestyle=':', color='green', alpha=0.5)
                self.ax.plot(x, och[0], label='B (orig)', linestyle=':', color='blue', alpha=0.5)
            if og is not None:
                self.ax.plot(x, og, label='Gray (orig)', linestyle=':', color='black', alpha=0.5)

        self.ax.set_xlim(0,255)
        self.ax.set_xlabel("Intensity")
        self.ax.set_ylabel("Count")

        handles, labels = self.ax.get_legend_handles_labels()
        if handles:
            self.ax.legend(loc='upper right', fontsize='small')
        self.figure.tight_layout()
        self.canvas.draw()
