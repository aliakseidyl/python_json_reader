from abc import ABC, abstractmethod
from domain.entities import Room


class AbstractSerializer(ABC):
    @abstractmethod
    def serialize(self, data: list[Room], save_path: str) -> None:
        raise NotImplementedError
