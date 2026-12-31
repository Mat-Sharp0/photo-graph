from graphlib import TopologicalSorter
from uuid import UUID

from photo_graph.engine.runtime.instance import GraphInstance


class GraphExecutor:

    def __init__(self, graph: GraphInstance) -> None:
        self.graph_instance = graph
        self.dependancie_graph = {}
        self.build_dependancie_graph()

    def build_dependancie_graph(self) -> dict[UUID, set[UUID]]:
        for uuid, node in self.graph_instance.nodes.items():
            self.dependancie_graph[uuid] = set()
            for parent_connection in node.input_connection.values():
                self.dependancie_graph[uuid].add(self.graph_instance.connections[parent_connection].source_node)
        return self.dependancie_graph
    
    def get_execution_order(self) -> tuple[UUID, ...]:
        ts = TopologicalSorter(self.dependancie_graph)
        return tuple(ts.static_order())
    
    def execute(self):
        for node in self.get_execution_order():
            self.graph_instance.execute(node)
