from typing import Any

from PySide6.QtCore import QSignalBlocker
from PySide6.QtWidgets import QWidget

from photo_graph.engine.port_definition import (
    InputPortDefinition,
    OutputPortDefinition,
    PortDefinition,
)


class PortInstance:
    def __init__(self, port: PortDefinition) -> None:
        self._name = port.name
        self._description = port.description
        self._value_type = port.VALUE_TYPE
        self._value: Any = None
        self._definition = port

    @property
    def name(self) -> str:
        return self._name

    @property
    def description(self) -> str:
        return self._description

    @property
    def value_type(self) -> type:
        return self._value_type

    @property
    def value(self) -> Any:
        return self._value

    @property
    def definition(self) -> PortDefinition:
        return self._definition

    @value.setter
    def value(self, value: Any) -> None:
        if not isinstance(value, self._value_type):
            raise TypeError(
                f"Expected {self._value_type.__name__}, got {type(value).__name__}"
            )
        self._value = value


class InputPortInstance(PortInstance):
    def __init__(self, port: InputPortDefinition) -> None:
        super().__init__(port)
        self._default_value = port.default_value
        self._value = port.default_value
        self._widget: QWidget | None = None

    @property
    def default_value(self) -> Any:
        return self._default_value

    @property
    def definition(self) -> InputPortDefinition:
        return self._definition  # type: ignore

    @PortInstance.value.setter
    def value(self, value: Any) -> None:
        if not isinstance(value, self._value_type):
            raise TypeError(
                f"Expected {self._value_type.__name__}, got {type(value).__name__}"
            )
        self._value = value
        if self.widget is not None:
            self._update_widget(value)

    @property
    def widget(self) -> QWidget | None:
        return self._widget

    def create_widget(self, parent: QWidget | None = None) -> QWidget:
        self._widget = self.definition.create_widget(parent)
        self.definition.connect_widget_signal(
            self._widget, self._on_widget_value_changed
        )
        return self._widget

    def _on_widget_value_changed(self, value: Any) -> None:
        self.value = value

    def _update_widget(self, value: Any) -> None:
        blocker = QSignalBlocker(self.widget)  # type: ignore  # noqa: F841
        self.definition.set_widget_value(self.widget, value)

    def get_widget_value(self):
        return self.definition.get_widget_value(self.widget)

    def _set_widget_value(self, value: Any):
        self.definition.set_widget_value(self.widget, value)


class OutputPortInstance(PortInstance):
    def __init__(self, port: OutputPortDefinition) -> None:
        super().__init__(port)

    @property
    def definition(self) -> OutputPortDefinition:
        return self._definition  # type: ignore
