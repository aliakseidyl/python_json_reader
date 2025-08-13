from domain.entities import Room, Student
from domain.joiners import AbstractJoiner


class RoomStudentsJoiner(AbstractJoiner):
    """Combine data from room and student files"""

    def __init__(self, rooms: list[Room], students: list[Student]):
        self.rooms = rooms
        self.students = students

    def join(self) -> list[Room]:
        """Join students into their rooms"""
        room_dict: dict[int, Room] = dict()

        for room in self.rooms:
            room_dict[room.id_] = room

        for student in self.students:
            if student.room in room_dict:
                room_dict[student.room].students.append(student)

        return list(room_dict.values())
