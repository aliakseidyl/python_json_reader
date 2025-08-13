from typing import Type
from domain.entities import Room, Student, AppParams
from domain.loaders import AbstractLoader
from domain.serializers import AbstractSerializer
from domain.joiners import AbstractJoiner


class App:
    """Handles the process of loading, merging, and saving room/student data."""
    def __init__(
        self,
        loader_cls: Type[AbstractLoader],
        joiner_cls: Type[AbstractJoiner],
        serializer_cls: Type[AbstractSerializer],
        params: AppParams
    ):
        self.loader_cls = loader_cls
        self.joiner_cls = joiner_cls
        self.serializer_cls = serializer_cls
        self.params = params

    def run(self) -> None:
        """Run the app: load the data, join rooms with students"""
        rooms = [
            Room(id_=x['id'], name=x['name'], students=[])
            for x in self.loader_cls(self.params.rooms_path).load()
        ]

        students =[
            Student(id_=x["id"], name=x["name"], room=x['room'])
            for x in self.loader_cls(self.params.students_path).load()
        ]
        joined = self.joiner_cls(rooms, students).join()
        self.serializer_cls().serialize(data=joined, save_path=self.params.save_path)
