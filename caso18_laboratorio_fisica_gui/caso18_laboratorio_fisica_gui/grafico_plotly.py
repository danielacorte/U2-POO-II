# grafico_plotly.py - widget que muestra una figura de Plotly dentro de PyQt6 (tema 2.5)
# Requiere: pip install plotly PyQt6-WebEngine
import os
import tempfile
from PyQt6.QtCore import QUrl
from PyQt6.QtWebEngineWidgets import QWebEngineView


class GraficoPlotly(QWebEngineView):
    """QWebEngineView con un método mostrar(fig) para dibujar una figura de Plotly."""

    def mostrar(self, fig):
        # Se guarda el HTML en un archivo temporal (setHtml falla con HTML > 2 MB)
        ruta = os.path.join(tempfile.gettempdir(), "grafico_plotly.html")
        fig.write_html(ruta, include_plotlyjs=True, full_html=True)
        self.load(QUrl.fromLocalFile(ruta))
