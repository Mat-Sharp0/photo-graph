from dataclasses import dataclass, field
from typing import TYPE_CHECKING
from uuid import UUID, uuid4

if TYPE_CHECKING:
    from photo_graph.engine.runtime.instance.graph_instance import GraphInstance


@dataclass
class ConnectionInstance:
    uuid: UUID = field(init=False)
    source_node: UUID
    source_port: str
    target_node: UUID
    target_port: str
    parent: GraphInstance

    def __post_init__(self):
        self.uuid = uuid4()