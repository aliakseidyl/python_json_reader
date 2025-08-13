from abc import ABC, abstractmethod
from domain.entities import Room


class AbstractJoiner(ABC):
    @abstractmethod
    def join(self) -> list[Room]:
        raise NotImplementedError
