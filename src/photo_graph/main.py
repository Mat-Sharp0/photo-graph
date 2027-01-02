import sys
from pathlib import Path

from photo_graph.engine import GraphExecutor, GraphInstance, NodeRegistry
from photo_graph.gui import Application, GraphController


def main() -> None:
    app = Application()
    graph = GraphInstance()
    register = NodeRegistry([Path(__file__).parent / "examples" / "nodes"])
    executor = GraphExecutor(graph)
    controller = GraphController(app.editor.graph, graph, executor)  # noqa: F841

    register.register_all_nodes()
    app.register_nodes(register.list_nodes_classes(), graph)
    app._main_window.run_action.triggered.connect(lambda: (executor.build_dependancie_graph(), executor.execute())) # type: ignore

    app.set_output_image("<Image>") #Set your owne image
    app.log("Test no info")
    app.log("Test info", "Info")
    app.log("Test success", "Success")
    app.log("Test warning", "Warning")
    app.log("Test error", "Error")

    sys.exit(app.run())


if __name__ == "__main__":
    main()
