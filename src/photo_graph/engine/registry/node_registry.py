import importlib.util
from pathlib import Path
from typing import Any

from photo_graph.engine.definitions import Node
from photo_graph.engine.runtime import GraphInstance, NodeInstance


class NodeRegistry:
    """Manages node discovery and loading"""

    def __init__(self, node_dirs: list[str | Path]) -> None:
        self.node_dirs = [Path(d) for d in node_dirs]
        self._node_classes: dict[str, type[Node]] = {}

    def discover_nodes(self) -> list[str]:
        """Scan node directories and return list of discovered node paths"""
        discovered = []

        for node_dir in self.node_dirs:
            if not node_dir.exists():
                continue

            for file_path in node_dir.glob("*.py"):
                if file_path.name.startswith("_"):
                    continue
                discovered.append(str(file_path))

        return discovered

    def register_node(self, node_file: str) -> str | None:
        """Register a single node from a file path"""
        path = Path(node_file)
        module_name = path.stem
        try:
            spec = importlib.util.spec_from_file_location(module_name, path)
            if spec is None or spec.loader is None:
                print(f"Could not load spec for {node_file}")
                return None

            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            if not hasattr(module, "NODE_CLASS"):
                print(f"No node_class found in {node_file}")
                return None

            node_class = module.NODE_CLASS

            if not issubclass(node_class, Node):
                print(f"Node {node_file} does not implement Node")
                return None

            node_name = node_class.NAME
            self._node_classes[node_name] = node_class

            print(f"Loaded node: {node_name} domain: {node_class.DOMAIN}")
            return node_name

        except Exception as e:  # noqa: BLE001
            print(f"Error loading node {node_file}: {e}")
            return None

    def register_all_nodes(self) -> list[str]:
        """Discover and register all nodes"""
        loaded = []
        for node_file in self.discover_nodes():
            node_name = self.register_node(node_file)
            if node_name:
                loaded.append(node_name)
        return loaded

    def get_node(self, name: str) -> type[Node]:
        """Get a loaded node by name"""
        if self._node_classes.get(name):
            return self._node_classes[name]
        else:
            raise ValueError(f"Node {name} doesn't exist")

    def list_nodes_name(self) -> list[str]:
        """List all loaded node names"""
        return list(self._node_classes.keys())

    def list_nodes_classes(self) -> list[type[Node]]:
        """List all loaded node names"""
        return list(self._node_classes.values())

    def unload_node(self, name: str) -> bool:
        """Unload a node and call its cleanup method"""
        if name not in self._node_classes:
            return False

        del self._node_classes[name]
        return True

    # This method is temporarily used for testing purposes. It exposes things that shouldn't be accessible as-is.
    def execute_node(self, name: str, inputs: dict[str, Any]) -> Any:
        """Execute a specific node"""
        node = self.get_node(name)
        if node is None:
            raise ValueError(f"Node not found: {name}")
        graph = GraphInstance()
        node_instance = NodeInstance(node, graph)
        node_instance._set_input_ports_value(inputs)
        node_instance.execute()
        return node_instance.get_output_ports_value()
