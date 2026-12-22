from typing import Any


class PortInstance:
    def __init__(self, name: str, description: str, value_type: type) -> None:
        self._name = name
        self._description = description
        self._value_type = value_type
        self._value: Any = None

    @property
    def name(self) -> str:
        return self._name

    @property
    def description(self) -> str:
        return self._description

    @property
    def value_type(self) -> type:
        return self._value_type

    @property
    def value(self) -> Any:
        return self._value

    @value.setter
    def value(self, value):
        self._value = value


class InputPortInstance(PortInstance):
    def __init__(
        self, name: str, description: str, value_type: type, default_value: Any
    ) -> None:
        super().__init__(name, description, value_type)
        self._default_value = default_value
        self._value = default_value

    @property
    def default_value(self) -> Any:
        return self._default_value


class OutputPortInstance(PortInstance):
    def __init__(self, name: str, description: str, value_type: type) -> None:
        super().__init__(name, description, value_type)
