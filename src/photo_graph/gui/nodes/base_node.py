from typing import Any, ClassVar

from NodeGraphQt import BaseNode, NodeBaseWidget
from PIL import ImageColor

from photo_graph.engine import Node
from photo_graph.engine.port_instance import InputPortInstance


class EngineNodeAdapter(BaseNode):
    """Adapts an engine Node to NodeGraphQt."""

    ENGINE_NODE_CLASS: ClassVar[type[Node]]

    def __init__(self):
        super().__init__()

        self.engine_node = self.ENGINE_NODE_CLASS()

        for name, definition in self.ENGINE_NODE_CLASS.INPUT_PORTS.items():
            self.add_input(name, color=ImageColor.getrgb(definition.COLOR))
            port = self.engine_node.get_input_port(name)
            widget = EngineInputWidgetAdapter(port, self.view)

            self.add_custom_widget(widget)

        for name, definition in self.ENGINE_NODE_CLASS.OUTPUT_PORTS.items():
            self.add_output(name, color=ImageColor.getrgb(definition.COLOR))


class EngineInputWidgetAdapter(NodeBaseWidget):
    """Wraps an engine input widget for NodeGraphQt."""

    def __init__(self, port: InputPortInstance, parent=None):
        super().__init__(parent, name=f"input_{port.name}", label=port.name)

        self._port = port
        self.set_custom_widget(port.create_widget())

    def get_value(self) -> Any:
        return self._port.value

    def set_value(self, value: Any) -> None:  # type: ignore
        self._port.value = value


def create_graph_node(engine_node_class: type[Node]) -> type[EngineNodeAdapter]:
    """Create a NodeGraphQt-compatible class from an engine node."""

    return type(
        engine_node_class.__name__,
        (EngineNodeAdapter,),
        {
            "__module__": engine_node_class.__module__,
            "__identifier__": engine_node_class.CATEGORY,
            "NODE_NAME": engine_node_class.NAME,
            "ENGINE_NODE_CLASS": engine_node_class,
        },
    )
