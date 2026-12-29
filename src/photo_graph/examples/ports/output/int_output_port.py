from dataclasses import dataclass
from typing import ClassVar

from photo_graph.engine import OutputPortDefinition


@dataclass
class IntOutputPort(OutputPortDefinition):
    VALUE_TYPE: ClassVar = int
    COLOR: ClassVar = "#B45000"
