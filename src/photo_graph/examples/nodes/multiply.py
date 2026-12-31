from typing import Any, ClassVar

from photo_graph.engine import Node
from photo_graph.examples.ports.input.int_input_port import IntInputPort
from photo_graph.examples.ports.output.int_output_port import IntOutputPort


class Multiply(Node):
    DOMAIN = "com.photo-graph"
    NAME = "Multiply"
    CATEGORY = "math.base"
    INPUT_PORTS: ClassVar = {
        "A": IntInputPort("A", "Lorem ipsum dolor sit amet", 5),
        "B": IntInputPort("B", "Lorem ipsum dolor sit amet", 6),
    }

    OUTPUT_PORTS: ClassVar = {
        "Out": IntOutputPort(name="Out", description="Lorem ipsum dolor sit amet")
    }

    def execute(self, inputs: dict[str, Any]) -> dict[str, Any]:
        a = inputs["A"]
        b = inputs["B"]
        c = a * b
        return {"Out": c}


NODE_CLASS = Multiply
