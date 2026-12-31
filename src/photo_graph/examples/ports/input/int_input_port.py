from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, ClassVar

from PySide6.QtWidgets import QSpinBox, QWidget

from photo_graph.engine import InputPortDefinition


@dataclass
class IntInputPort(InputPortDefinition):
    VALUE_TYPE: ClassVar = int
    COLOR: ClassVar = "#FFFFFF"

    def create_widget(self, parent: QWidget | None = None) -> QWidget:
        spinbox = QSpinBox(parent)
        spinbox.setValue(self.default_value)
        return spinbox

    def get_widget_value(self, widget: QSpinBox):
        return widget.value()

    def connect_widget_signal(
        self, widget: QSpinBox, callback: Callable[[Any], None]
    ) -> None:
        widget.valueChanged.connect(callback)  # type: ignore

    def set_widget_value(self, widget: QSpinBox, value) -> None:
        widget.setValue(value)
