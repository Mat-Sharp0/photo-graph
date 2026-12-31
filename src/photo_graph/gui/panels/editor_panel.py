from NodeGraphQt import NodeGraph
from PySide6.QtWidgets import QVBoxLayout, QWidget

from photo_graph.engine import GraphInstance, Node
from photo_graph.gui.nodes import create_graph_node


class EditorPanel(QWidget):
    def __init__(self) -> None:
        super().__init__()

        self._setup_ui()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.graph = NodeGraph()
        # self.register_node(Add)
        # self.register_node(Multiply)

        layout.addWidget(self.graph.widget)

    def register_node(self, engine_node_class: type[Node], parent: GraphInstance) -> None:
        graph_node = create_graph_node(engine_node_class, parent)
        self.graph.register_node(graph_node)
