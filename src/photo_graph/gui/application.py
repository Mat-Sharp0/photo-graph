import sys
from collections.abc import Callable
from pathlib import Path
from typing import Literal

from PIL import Image
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QApplication

from photo_graph.engine import GraphInstance, Node
from photo_graph.gui.main_window import MainWindow
from photo_graph.gui.panels import EditorPanel
from photo_graph.gui.utils import pil_to_pixmap


class Application:
    def __init__(self) -> None:
        self._qt_app = QApplication.instance()
        if self._qt_app is None:
            self._qt_app = QApplication(sys.argv)

        self._main_window = MainWindow()
        self._error_count = 0
        self._warning_count = 0
        self._success_count = 0
        self._info_count = 0

    @property
    def editor(self) -> EditorPanel:
        return self._main_window.editor

    @property
    def error_count(self) -> int:
        return self._error_count

    @property
    def warning_count(self) -> int:
        return self._warning_count

    @property
    def success_count(self) -> int:
        return self._success_count

    @property
    def info_count(self) -> int:
        return self._info_count

    @error_count.setter
    def error_count(self, value: int) -> None:
        self._error_count = value
        self._main_window.set_error_count(self.error_count)

    @warning_count.setter
    def warning_count(self, value: int) -> None:
        self._warning_count = value
        self._main_window.set_warning_count(self.warning_count)

    @success_count.setter
    def success_count(self, value: int) -> None:
        self._success_count = value

    @info_count.setter
    def info_count(self, value: int) -> None:
        self._info_count = value
        self._main_window.set_info_count(self.info_count)

    def run(self) -> int:
        self._main_window.show()
        return self._qt_app.exec()

    def connect_run(self, callback: Callable[[], None]) -> None:
        self._main_window.run_action.triggered.connect(callback) # type: ignore

    def register_node(self, node_class: type[Node], parent: GraphInstance) -> None:
        self._main_window.editor.register_node(node_class, parent)

    def register_nodes(self, node_classes: list[type[Node]], parent: GraphInstance) -> None:
        for node_class in node_classes:
            self.register_node(node_class, parent)

    def set_output_image(self, image: Image.Image | QPixmap | Path | str) -> None:
        if isinstance(image, Image.Image):
            pixmap = pil_to_pixmap(image)
        elif isinstance(image, QPixmap):
            pixmap = image
        elif isinstance(image, (Path, str)):
            pixmap = QPixmap(image)
        else:
            raise TypeError(
                f"Expected Image | QPixmap | Path | str, got {type(image).__name__}"
            )
        self._main_window.output.set_image(pixmap)

    def log(
        self,
        message: str,
        type: Literal["Error", "Warning", "Success", "Info"] = "Info",
    ) -> None:
        match type:
            case "Error":
                color = "#FF7B72"
                label = "[ERROR]"
                self.error_count += 1

            case "Warning":
                color = "#F2C879"
                label = "[WARNING]"
                self.warning_count += 1

            case "Success":
                color = "#8BD49C"
                label = "[SUCCESS]"
                self.success_count += 1

            case "Info":
                color = "#DDE6ED"
                label = "[INFO]"
                self.info_count += 1

        self._main_window.console.append_message(f"{label} {message}", color)

    def set_execution_status(self, status: str) -> None:
        self._main_window.set_execution_status(status)
