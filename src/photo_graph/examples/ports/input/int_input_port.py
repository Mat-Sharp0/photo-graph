from dataclasses import dataclass
from typing import ClassVar

from photo_graph.engine import InputPortDefinition


@dataclass
class IntInputPort(InputPortDefinition):
    VALUE_TYPE: ClassVar = int
    COLOR: ClassVar = (255, 255, 255)

    # def create_widget(self) -> QWidget:
    #     pass
