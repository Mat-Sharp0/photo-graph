from abc import ABC, abstractmethod
from typing import Any, ClassVar

from photo_graph.engine.definitions.port_definition import (
    InputPortDefinition,
    OutputPortDefinition,
)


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
                DOMAIN = 'com.github.Mat-Sharp0'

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

    @abstractmethod
    def execute(self, inputs: dict[str, Any]) -> dict[str, Any]:
        pass
