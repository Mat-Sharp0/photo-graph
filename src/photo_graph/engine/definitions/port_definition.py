from abc import ABC, abstractmethod
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, ClassVar

from PySide6.QtWidgets import QWidget


@dataclass
class PortDefinition(ABC):
    """Base class that all port must inherit from"""

    VALUE_TYPE: ClassVar[type]
    """Port's type"""

    COLOR: ClassVar[str] = "#808080"
    """Port's color"""

    name: str
    """Port's name"""

    description: str
    """Port's description"""


@dataclass
class InputPortDefinition(PortDefinition):
    """Base class that all input port must inherit from"""

    default_value: Any
    """Port's default_value"""

    def __init_subclass__(cls, **kwargs):
        class_variable = ["VALUE_TYPE"]
        super().__init_subclass__(**kwargs)
        for i in class_variable:
            if not hasattr(cls, i):
                raise TypeError(f"{cls.__name__} must define {i} class variable")

    @abstractmethod
    def create_widget(self, parent: QWidget | None = None) -> QWidget:
        pass

    @abstractmethod
    def get_widget_value(self, widget) -> Any:
        pass

    @abstractmethod
    def connect_widget_signal(self, widget, callback: Callable[[Any], None]) -> None:
        """Connect the widget's value-change signal to a callback."""

    @abstractmethod
    def set_widget_value(self, widget, value: Any) -> None:
        pass


@dataclass
class OutputPortDefinition(PortDefinition):
    """Base class that all output port must inherit from"""

    def __init_subclass__(cls, **kwargs):
        class_variable = ["VALUE_TYPE"]
        super().__init_subclass__(**kwargs)
        for i in class_variable:
            if not hasattr(cls, i):
                raise TypeError(f"{cls.__name__} must define {i} class variable")
