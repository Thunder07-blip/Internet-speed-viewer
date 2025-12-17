from PySide6.QtWidgets import QMainWindow
from .widget import SpeedWidget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Internet Speed Viewer")
        self.resize(800, 500)

        self.widget = SpeedWidget()
        self.widget.show()
