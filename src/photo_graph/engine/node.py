from abc import ABC, abstractmethod
from typing import Any, ClassVar

from photo_graph.engine.port_definition import InputPortDefinition, OutputPortDefinition
from photo_graph.engine.port_instance import InputPortInstance, OutputPortInstance


# Child module have to define an NODE_CLASS = Foo(Node)
class Node(ABC):
    """Base class that all nodes must inherit from"""

    DOMAIN: ClassVar[str]
    """
    Unique node identifier domain. eg. ``"com.github.Mat-Sharp0"``

    .. important:: re-implement this attribute to provide a unique node type.
    
        .. code-block:: python
            :linenos:
    
            class ExampleNode(Node):
    
                # unique node identifier domain.
                __domain__ = 'com.github.Mat-Sharp0'

                ...
    
    :return: node type domain.
    :rtype: str
    
    :meta hide-value:
    """

    NAME: ClassVar[str]

    CATEGORY: ClassVar[str]
    INPUT_PORTS: ClassVar[dict[str, InputPortDefinition]]
    OUTPUT_PORTS: ClassVar[dict[str, OutputPortDefinition]]

    def __init_subclass__(cls, **kwargs):
        class_variable = ["DOMAIN", "NAME", "CATEGORY"]
        super().__init_subclass__(**kwargs)
        for i in class_variable:
            if not hasattr(cls, i):
                raise TypeError(f"{cls.__name__} must define {i} class variable")

        if not hasattr(cls, "INPUT_PORTS"):
            cls.INPUT_PORTS = {}
        if not hasattr(cls, "OUTPUT_PORTS"):
            cls.OUTPUT_PORTS = {}

    def __init__(self) -> None:
        self._input_ports: dict[str, InputPortInstance] = {}
        self._output_ports: dict[str, OutputPortInstance] = {}
        for name, port in self.INPUT_PORTS.items():
            self._input_ports[name] = InputPortInstance(
                name, port.description, port.VALUE_TYPE, port.default_value
            )

        for name, port in self.OUTPUT_PORTS.items():
            self._output_ports[name] = OutputPortInstance(
                name, port.description, port.VALUE_TYPE
            )

    def get_input_port_value(self, name: str) -> Any:
        if self._input_ports.get(name):
            return self._input_ports[name].value
        else:
            raise ValueError(f"Port {name} dont exist")

    def get_input_port(self, name: str) -> InputPortInstance:
        if self._input_ports.get(name):
            return self._input_ports[name]
        else:
            raise ValueError(f"Port {name} dont exist")

    def set_output_port_value(self, name: str, value: Any) -> None:
        if self._output_ports.get(name):
            self._output_ports[name].value = value
        else:
            raise ValueError(f"Port {name} dont exist")

    def get_output_port(self, name: str) -> OutputPortInstance:
        if self._output_ports.get(name):
            return self._output_ports[name]
        else:
            raise ValueError(f"Port {name} dont exist")

    # These methods are temporarily used for testing purposes. They expose things that shouldn't be accessible as-is.
    def _get_output_ports(self) -> dict[str, OutputPortInstance]:
        return self._output_ports

    def _get_input_ports(self) -> dict[str, InputPortInstance]:
        return self._input_ports

    def _set_input_ports_value(self, values: dict[str, Any]):
        for name, value in values.items():
            self._input_ports[name].value = value

    @abstractmethod
    def execute(self) -> None:
        pass
