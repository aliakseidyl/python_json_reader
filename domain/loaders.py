from abc import ABC, abstractmethod
from domain.entities import Room, Student


class AbstractLoader(ABC):
    @abstractmethod
    def load(self)-> list[Room | Student]:
        raise NotImplementedError
