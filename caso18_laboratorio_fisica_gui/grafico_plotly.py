import os
import tempfile
from PyQt6.QtCore import QUrl
from PyQt6.QtWebEngineWidgets import QWebEngineView

class GraficoPlotly(QWebEngineView):
    

    def mostrar(self, fig):
        ruta = os.path.join(tempfile.gettempdir(), "grafico_plotly.html")
        fig.write_html(ruta, include_plotlyjs=True, full_html=True)
        self.load(QUrl.fromLocalFile(ruta))
