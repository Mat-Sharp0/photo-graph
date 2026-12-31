from pathlib import Path

from photo_graph.engine import GraphExecutor, GraphInstance, NodeInstance, NodeRegistry


def engine_test():
    register = NodeRegistry([Path(__file__).parent / "examples" / "nodes"])

    register.register_all_nodes()

    for i in register.list_nodes_name():
        print(i)

    # res = register.execute_node("Multiply", {"A": 5, "B": 3})
    res = register.execute_node("Add", {"A": 5, "B": 3})

    for name, value in res.items():
        print(f"{name}: {value}")

def node_test():
    register = NodeRegistry([Path(__file__).parent / "examples" / "nodes"])

    register.register_all_nodes()

    for i in register.list_nodes_name():
        print(i)

    graph = GraphInstance()
    add1 = NodeInstance(register.get_node("Add"), graph)
    add2 = NodeInstance(register.get_node("Add"), graph)
    mul1 = NodeInstance(register.get_node("Multiply"), graph)

    add1._set_input_ports_value({"A": 2, "B": 1})
    add2._set_input_ports_value({"A": 2, "B": 4})

    graph.add_connection(add1.uuid, "Out", mul1.uuid, "A")
    graph.add_connection(add2.uuid, "Out", mul1.uuid, "B")
    executor = GraphExecutor(graph)
    executor.execute()

    print(f"add1 out : {add1.get_output_ports_value()}")
    print(f"add2 out : {add2.get_output_ports_value()}")
    print(f"mul1 in : {mul1.get_input_ports_value()}")
    print(f"mul1 out : {mul1.get_output_ports_value()}")


def main() -> None:
    print("Hello from photo-graph!")
    # engine_test()
    node_test()
