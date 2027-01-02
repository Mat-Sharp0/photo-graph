from uuid import UUID

from NodeGraphQt import NodeGraph, Port

from photo_graph.engine import GraphExecutor, GraphInstance
from photo_graph.gui.nodes.base_node import EngineNodeAdapter


class GraphController:
    def __init__(self, editor: NodeGraph, graph: GraphInstance, executor: GraphExecutor) -> None:
        self._editor = editor
        self._graph= graph
        self._executor = executor

        self._node_mapping: dict[str, UUID] = {}
        self._connection_mapping: dict[tuple[Port, Port], UUID] = {}
        self._connect_signals()

    def execute(self) -> None:
        self._executor.build_dependancie_graph()
        self._executor.execute()
        

    def _connect_signals(self) -> None:
        self._editor.node_created.connect(self._on_node_created)  # type: ignore
        self._editor.nodes_deleted.connect(self._on_nodes_deleted)  # type: ignore
        self._editor.port_connected.connect(self._on_port_connected)  # type: ignore
        self._editor.port_disconnected.connect(self._on_port_disconnected)  # type: ignore

    def _on_node_created(self, node: EngineNodeAdapter):
        self._graph.add_node(node.node_instance)
        self._node_mapping[node.id] = node.node_instance.uuid

    def _on_nodes_deleted(self, node_ids: list[str]) -> None:
        for node_id in node_ids:
            node_uuid = self._node_mapping.pop(node_id, None)
            if node_uuid is not None:
                self._graph.remove_node(node_uuid)


    def _on_port_connected(self, target_port: Port, source_port: Port) -> None:
        connection = self._graph.add_connection(source_port.node().node_instance.uuid,
                                   source_port.name(),
                                   target_port.node().node_instance.uuid,
                                   target_port.name())
        self._connection_mapping[(source_port, target_port)] = connection
        target_port.node().set_input_enabled(target_port.name(), False)
        

    def _on_port_disconnected(self, target_port: Port, source_port: Port) -> None:
        connection_uuid = self._connection_mapping.pop((source_port, target_port))
        if connection_uuid is not None:
            self._graph.remove_connection(connection_uuid)

        target_port.node().set_input_enabled(target_port.name(), True)
        
    
    # def _on_any(self):
    #     self._executor.build_dependancie_graph()
    #     self._executor.execute()