from typing import Any
from uuid import UUID

from photo_graph.engine.definitions import Node
from photo_graph.engine.runtime.instance.connection_instance import ConnectionInstance
from photo_graph.engine.runtime.instance.node_instance import NodeInstance


class GraphInstance:
    def __init__(self) -> None:
        self._nodes: dict[UUID, NodeInstance] = {}
        self._connections: dict[UUID, ConnectionInstance] = {}

    @property
    def nodes(self) -> dict[UUID, NodeInstance]:
        return self._nodes

    @property
    def connections(self) -> dict[UUID, ConnectionInstance]:
        return self._connections

    def add_node(self, node: type[Node] | NodeInstance) -> UUID:
        if isinstance(node, NodeInstance):
            node.parent = self
            node_instance = node
        else:
            node_instance = NodeInstance(node, self)
        self._nodes[node_instance.uuid] = node_instance
        return node_instance.uuid

    def add_connection(self, source_node: UUID, source_port: str, target_node: UUID, target_port: str) -> UUID:
        if source_node not in self._nodes:
            raise ValueError(f"{source_node} does not exist in the graph")
        if target_node not in self._nodes:
            raise ValueError(f"{target_node} does not exist in the graph")
        if source_port not in self._nodes[source_node].output_ports:
            raise ValueError(f"{source_port} does not exist in the node {source_node} in the graph")
        if target_port not in self._nodes[target_node].input_ports:
            raise ValueError(f"{target_port} does not exist in the node {target_node} in the graph")
        if not issubclass(self._nodes[source_node].get_output_port_type(source_port),
                          self._nodes[target_node].get_input_port_type(target_port)):
            raise ValueError(f"{self._nodes[source_node].get_output_port_type(source_port)} is not compatible with {self._nodes[target_node].get_input_port_type(target_port)}")  # noqa: TRY004
        
        if target_port in self._nodes[target_node].input_connection:
            self.remove_connection(self._nodes[target_node].input_connection[target_port])
        
        connection = ConnectionInstance(source_node, source_port, target_node, target_port, self)
        self._connections[connection.uuid] = connection
        self._nodes[connection.source_node].output_connection[connection.source_port].append(connection.uuid)
        self._nodes[connection.target_node].input_connection[connection.target_port] = connection.uuid

        return connection.uuid

    def remove_node(self, node: UUID):
        connections = [
            connection.uuid
            for connection in self._connections.values()
            if connection.source_node == node
            or connection.target_node == node
        ]
        for connection in connections:
            self.remove_connection(connection)
        self._nodes.pop(node)

    def remove_connection(self, connection: UUID):
        connection_inst = self._connections[connection]
        source = self._nodes[connection_inst.source_node]
        target = self._nodes[connection_inst.target_node]

        if connection in source.output_connection[connection_inst.source_port]:
            source.output_connection[connection_inst.source_port].remove(connection_inst.uuid)
        
        if target.input_connection.get(connection_inst.target_port) == connection:
            target.input_connection.pop(connection_inst.target_port)
        
        self._connections.pop(connection_inst.uuid)

    
    def get_input_port_value(self, node: UUID, port: str):
        return self._nodes[node].get_input_port_value(port)

    def get_output_port_value(self, node: UUID, port: str):
        return self._nodes[node].get_output_port_value(port)
    
    def set_output_port_value(self, node: UUID, port: str, value: Any):
        self._nodes[node].set_output_port_value(port, value)

    def execute(self, node: UUID):
        self._nodes[node].execute()