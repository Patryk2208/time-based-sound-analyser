import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np


class PlotEmbedder:
    """Klasa pomocnicza do zarządzania wykresami w Tkinter."""

    def __init__(self, parent, figsize=(8, 4), dpi=100):
        self.fig, self.ax = plt.subplots(figsize=figsize, dpi=dpi)
        self.canvas = FigureCanvasTkAgg(self.fig, master=parent)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)

    def clear(self):
        """Czyści wykres."""
        self.ax.clear()

    def plot_waveform(self, time, signal, title="Przebieg czasowy"):
        """Rysuje przebieg czasowy."""
        self.clear()
        self.ax.plot(time, signal, 'b-', linewidth=0.5)
        self.ax.set_xlabel('Czas [s]')
        self.ax.set_ylabel('Amplituda')
        self.ax.set_title(title)
        self.ax.grid(True, alpha=0.3)
        self.canvas.draw()

    def plot_with_silence(self, time, signal, silence_regions, title="Detekcja ciszy"):
        """Rysuje przebieg z zaznaczonymi regionami ciszy."""
        self.clear()
        self.ax.plot(time, signal, 'b-', linewidth=0.5, alpha=0.7)

        for start, end in silence_regions:
            self.ax.axvspan(start, end, alpha=0.3, color='gray')

        self.ax.set_xlabel('Czas [s]')
        self.ax.set_ylabel('Amplituda')
        self.ax.set_title(title)
        self.ax.grid(True, alpha=0.3)
        self.canvas.draw()

    def plot_frame_features(self, time_frames, features_dict):
        """Rysuje wykresy parametrów ramkowych."""
        self.clear()

        num_features = len(features_dict)
        if num_features == 0:
            return

        # Tworzenie subplotów
        self.fig.clear()
        axes = self.fig.subplots(num_features, 1, sharex=True)

        if num_features == 1:
            axes = [axes]

        for idx, (name, values) in enumerate(features_dict.items()):
            axes[idx].plot(time_frames, values, linewidth=1.5)
            axes[idx].set_ylabel(name)
            axes[idx].grid(True, alpha=0.3)

        axes[-1].set_xlabel('Czas [s]')
        self.fig.tight_layout()
        self.canvas.draw()