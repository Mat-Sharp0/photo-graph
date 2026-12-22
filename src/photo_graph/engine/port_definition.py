from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass
from typing import Any, ClassVar


@dataclass
class PortDefinition(ABC):
    """Base class that all port must inherit from"""

    VALUE_TYPE: ClassVar[type]
    """Port's type"""

    COLOR: ClassVar[tuple[float, float, float]] = (128, 128, 128)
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

    # @abstractmethod
    # def create_widget(self) -> QWidget:
    #     pass


@dataclass
class OutputPortDefinition(PortDefinition):
    """Base class that all output port must inherit from"""

    def __init_subclass__(cls, **kwargs):
        class_variable = ["VALUE_TYPE"]
        super().__init_subclass__(**kwargs)
        for i in class_variable:
            if not hasattr(cls, i):
                raise TypeError(f"{cls.__name__} must define {i} class variable")
