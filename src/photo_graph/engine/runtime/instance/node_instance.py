from typing import TYPE_CHECKING, Any
from uuid import UUID, uuid4

from photo_graph.engine.definitions import Node
from photo_graph.engine.runtime.instance.port_instance import (
    InputPortInstance,
    OutputPortInstance,
)

if TYPE_CHECKING:
    from photo_graph.engine.runtime.instance.graph_instance import GraphInstance


class NodeInstance:

    def __init__(self, node_class: type[Node], parent: GraphInstance) -> None:
        self._uuid = uuid4()
        self.node_class = node_class
        self.node = node_class()
        self.input_ports = {
            name : InputPortInstance(port)
            for name, port in self.node_class.INPUT_PORTS.items()
        }
        self.output_ports = {
            name : OutputPortInstance(port)
            for name, port in self.node_class.OUTPUT_PORTS.items()
        }
        self.input_connection: dict[str, UUID] = {}
        self.output_connection: dict[str, list[UUID]] = {name: [] for name in self.node_class.OUTPUT_PORTS}
        self.parent = parent
        self.parent.add_node(self)

    @property
    def uuid(self) -> UUID:
        return self._uuid


    def get_input_port_value(self, port: str) -> Any:
        if port in self.input_ports:
            if port in self.input_connection:
                connection = self.parent._connections[self.input_connection[port]]
                return self.parent._nodes[connection.source_node].get_output_port_value(connection.source_port)
            else:
                return self.input_ports[port].value
        else:
            raise ValueError(f"Port {port} dont exist")

    def get_input_ports_value(self) -> dict[str, Any]:
        return {port: self.get_input_port_value(port) for port in self.input_ports}

    def get_input_port_type(self, port: str) -> type[Any]:
        return self.input_ports[port].value_type

    def _set_input_port_value(self, port: str, value: Any):
        if port in self.input_ports:
            self.input_ports[port].value = value
        else:
            raise ValueError(f"Port {port} dont exist")

    def _set_input_ports_value(self, values: dict[str, Any]):
            for port, value in values.items():
                self._set_input_port_value(port, value)


    def get_output_port_value(self, port: str) -> Any:
        if port in self.output_ports:
            return self.output_ports[port].value
        else:
            raise ValueError(f"Port {port} dont exist")

    def get_output_ports_value(self) -> dict[str, Any]:
            return {port: self.get_output_port_value(port) for port in self.output_ports}

    def get_output_port_type(self, port: str) -> type[Any]:
            return self.output_ports[port].value_type
        
    def set_output_port_value(self, port: str, value: Any):
        if port in self.output_ports:
            self.output_ports[port].value = value
            # for i in self.output_connection.get(port, []):
            #     connection = self.parent._connections[i]
            #     self.parent._nodes[connection.target_node]._set_input_port_value(connection.target_port, value)
        else:
            raise ValueError(f"Port {port} dont exist")

    def set_output_ports_value(self, values: dict[str, Any]):
        for port, value in values.items():
            self.set_output_port_value(port, value)


    def execute(self):
        self.set_output_ports_value(self.node.execute(self.get_input_ports_value()))
