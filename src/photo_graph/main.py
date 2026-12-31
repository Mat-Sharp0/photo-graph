import sys
from pathlib import Path

from photo_graph.engine import NodeRegistry
from photo_graph.engine import GraphInstance
from photo_graph.gui import Application


def main() -> None:
    app = Application()

    register = NodeRegistry([Path(__file__).parent / "examples" / "nodes"])
    graph = GraphInstance()
    register.register_all_nodes()
    app.register_nodes(register.list_nodes_classes(), graph)

    app.set_output_image("<Image>") #Set your owne image
    app.log("Test no info")
    app.log("Test info", "Info")
    app.log("Test success", "Success")
    app.log("Test warning", "Warning")
    app.log("Test error", "Error")

    sys.exit(app.run())


if __name__ == "__main__":
    main()
