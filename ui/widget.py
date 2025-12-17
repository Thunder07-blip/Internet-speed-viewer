from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QApplication
from PySide6.QtCore import Qt, QPoint, QEvent
from .graph import SpeedGraph

class SpeedWidget(QWidget):
    def __init__(self):
        super().__init__()

        self._drag_pos = QPoint()

        self.setWindowFlags(
            Qt.WindowStaysOnTopHint |
            Qt.FramelessWindowHint |
            Qt.Tool
        )

        self.setFixedSize(260, 160)

        layout = QVBoxLayout()
        layout.setContentsMargins(4, 4, 4, 4)

        self.graph = SpeedGraph(window_seconds=10)
        layout.addWidget(self.graph.plot)

        self.setLayout(layout)

        # Speed Label (Overlay)
        self.speed_label = QLabel("0.00 KB", self)
        self.speed_label.setStyleSheet("""
            color: red;
            font-weight: bold;
            font-family: Segoe UI;
            background-color: rgba(0, 0, 0, 200);
            padding: 4px;
            border-radius: 4px;
        """)
        self.speed_label.adjustSize()
        self.speed_label.move(self.width() - self.speed_label.width() - 10, 10)

        # Context Menu
        self.setContextMenuPolicy(Qt.CustomContextMenu)
        self.customContextMenuRequested.connect(lambda _: QApplication.quit())

        # ✅ Install event filter so dragging works over graph AND label
        self.graph.plot.installEventFilter(self)
        self.graph.plot.viewport().installEventFilter(self)
        self.speed_label.installEventFilter(self)

    # -------- Event Filter for Dragging (Child Widgets) --------
    def eventFilter(self, obj, event):
        if event.type() == QEvent.MouseButtonPress and event.buttons() == Qt.LeftButton:
            self._drag_pos = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            return True

        if event.type() == QEvent.MouseMove and event.buttons() == Qt.LeftButton:
            self.move(event.globalPosition().toPoint() - self._drag_pos)
            return True

        return super().eventFilter(obj, event)

    # -------- Native Events for Dragging (Widget Background) --------
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self._drag_pos = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.LeftButton:
            self.move(event.globalPosition().toPoint() - self._drag_pos)
            event.accept()

    def update_speed_text(self, speed_bytes: float):
        # Dynamic unit conversion, minimum KB
        if speed_bytes < 1024**2:
            text = f"{speed_bytes/1024:.2f} KB"
        elif speed_bytes < 1024**3:
            text = f"{speed_bytes/(1024**2):.2f} MB"
        else:
            text = f"{speed_bytes/(1024**3):.2f} GB"

        self.speed_label.setText(text)
        self.speed_label.adjustSize()
        # Move to top-right with 10px margin
        self.speed_label.move(self.width() - self.speed_label.width() - 10, 10)
