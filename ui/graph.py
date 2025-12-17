import pyqtgraph as pg
from PySide6.QtGui import QColor

class SpeedGraph:
    def __init__(self, window_seconds=10):
        self.window = window_seconds
        self.data = []

        self.plot = pg.PlotWidget()
        self.plot.setBackground("#121212")
        self.plot.showGrid(x=True, y=True, alpha=0.3)

        # Disable ALL mouse interaction
        self.plot.setMouseEnabled(x=False, y=False)
        self.plot.setMenuEnabled(False)
        self.plot.hideButtons()

        # Fixed X, auto Y
        self.plot.enableAutoRange(x=False, y=True)
        self.plot.setXRange(0, self.window)

        # Line style
        pen = pg.mkPen(QColor(0, 200, 255), width=2)
        self.curve = self.plot.plot(pen=pen)

        # ---- Custom Y-axis tick formatting (K / M / G only) ----
        axis = self.plot.getAxis('left')

        def speed_formatter(values, scale, spacing):
            labels = []
            for v in values:
                if v >= 1024 * 1024:      # GB/s (values in KB/s)
                    labels.append(f"{int(v / (1024*1024))}G")
                elif v >= 1024:           # MB/s
                    labels.append(f"{int(v / 1024)}M")
                elif v >= 1:
                    labels.append(f"{int(v)}K")  
                elif v == 0:
                    labels.append(f"{int(v)}K")       
                else:                     # KB/s
                    labels.append(f"{v:.2f}K")
            return labels

        axis.tickStrings = speed_formatter
        axis.setLabel("")   # ✅ ensure NO axis label

    def update(self, value: float):
        self.data.append(float(value))
        if len(self.data) > self.window:
            self.data = self.data[-self.window:]

        x = list(range(len(self.data)))
        self.curve.setData(x, self.data)
