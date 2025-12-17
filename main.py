import sys
import psutil
import pyqtgraph as pg
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QTimer
from ui.widget import SpeedWidget

pg.setConfigOptions(antialias=True)

class NetworkSampler:
    def __init__(self):
        self.prev = psutil.net_io_counters()

    def sample(self):
        now = psutil.net_io_counters()
        down = now.bytes_recv - self.prev.bytes_recv
        self.prev = now
        return down

app = QApplication(sys.argv)

widget = SpeedWidget()
widget.show()

sampler = NetworkSampler()

def update():
    speed_bytes = sampler.sample()
    widget.update_speed_text(speed_bytes)
    widget.graph.update(speed_bytes / 1024)

timer = QTimer()
timer.timeout.connect(update)
timer.start(1000)

sys.exit(app.exec())
