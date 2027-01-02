from typing import Any, ClassVar

from NodeGraphQt import BaseNode, NodeBaseWidget
from PIL import ImageColor

from photo_graph.engine import GraphInstance, Node, NodeInstance


class EngineNodeAdapter(BaseNode):
    """Adapts an engine Node to NodeGraphQt."""

    ENGINE_NODE_CLASS: ClassVar[type[Node]]
    PARENT: ClassVar[GraphInstance]

    def __init__(self):
        super().__init__()

        self._node_instance = NodeInstance(self.ENGINE_NODE_CLASS, self.PARENT)
        self._input_widgets: dict[str, EngineInputWidgetAdapter] = {}


        for name, definition in self.ENGINE_NODE_CLASS.INPUT_PORTS.items():
            self.add_input(name, color=ImageColor.getrgb(definition.COLOR))

            widget = EngineInputWidgetAdapter(self._node_instance, name, self.view)
            self._input_widgets[name] = widget
            self.add_custom_widget(widget)

        for name, definition in self.ENGINE_NODE_CLASS.OUTPUT_PORTS.items():
            self.add_output(name, color=ImageColor.getrgb(definition.COLOR))

    @property
    def node_instance(self) -> NodeInstance:
        return self._node_instance

    def set_input_enabled(self, port: str, enabled: bool) -> None:
        self._input_widgets[port].set_enabled(enabled)

class EngineInputWidgetAdapter(NodeBaseWidget):
    """Wraps an engine input widget for NodeGraphQt."""

    def __init__(self, node_instance: NodeInstance, port: str, parent=None):
        definition = node_instance.input_ports[port]
        super().__init__(parent, name=f"input_{definition.name}", label=definition.name)

        self._node_instance = node_instance
        self._port_name = port

        self._input_widget = definition.create_widget()
        self.set_custom_widget(self._input_widget)

    def set_enabled(self, enabled: bool) -> None:
        self._input_widget.setEnabled(enabled)

    def get_value(self) -> Any:
        return self._node_instance.get_input_port_value(self._port_name)
    
    def set_value(self, value: Any) -> None:  # type: ignore
        self._node_instance._set_input_port_value(self._port_name, value)


def create_graph_node(engine_node_class: type[Node], parent: GraphInstance) -> type[EngineNodeAdapter]:
    """Create a NodeGraphQt-compatible class from an engine node."""

    return type(
        engine_node_class.__name__,
        (EngineNodeAdapter,),
        {
            "__module__": engine_node_class.__module__,
            "__identifier__": engine_node_class.CATEGORY,
            "NODE_NAME": engine_node_class.NAME,
            "ENGINE_NODE_CLASS": engine_node_class,
            "PARENT": parent
        },
    )
