import sys
from pathlib import Path

from photo_graph.engine import GraphExecutor, GraphInstance, NodeRegistry
from photo_graph.gui import Application, GraphController


def main() -> None:
    app = Application()

    graph = GraphInstance()
    executor = GraphExecutor(graph)

    controller = GraphController(app.editor.graph, graph, executor)

    nodes_directory = Path(__file__).parent / "examples" / "nodes"
    registry = NodeRegistry([nodes_directory])
    registry.register_all_nodes()
    app.register_nodes(registry.list_nodes_classes(), graph)
    app.connect_run(controller.execute)
    
    app.set_output_image("<Image>") #Set your owne image
    app.log("Test no info")
    app.log("Test info", "Info")
    app.log("Test success", "Success")
    app.log("Test warning", "Warning")
    app.log("Test error", "Error")

    sys.exit(app.run())


if __name__ == "__main__":
    main()
