from pathlib import Path

from photo_graph.engine import NodeRegistry


def engine_test():
    register = NodeRegistry([Path(__file__).parent / "examples" / "nodes"])

    register.register_all_nodes()

    for i in register.list_nodes_name():
        print(i)

    # res = register.execute_node("Multiply", {"A": 5, "B": 3})
    res = register.execute_node("Add", {"A": 5, "B": 3})

    for name, port in res.items():
        print(f"{name}: {port.value}")


def main() -> None:
    print("Hello from photo-graph!")
    engine_test()
