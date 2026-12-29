from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QLabel, QSizePolicy, QVBoxLayout, QWidget


class OutputPanel(QWidget):
    def __init__(self) -> None:
        super().__init__()

        self._source_pixmap = QPixmap()
        self._setup_ui()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.image_label = QLabel()
        self.image_label.setSizePolicy(
            QSizePolicy.Policy.Ignored,
            QSizePolicy.Policy.Ignored,
        )
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image_label.setText("No image available")

        layout.addWidget(self.image_label)
        self.setStyleSheet("background-color: #566876;")

    def set_image(self, image: QPixmap) -> None:
        self._source_pixmap = image
        self._update_preview()

    def _update_preview(self) -> None:
        if self._source_pixmap.isNull():
            return

        scaled = self._source_pixmap.scaled(
            self.image_label.size(),
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation,
        )

        self.image_label.setPixmap(scaled)

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self._update_preview()
