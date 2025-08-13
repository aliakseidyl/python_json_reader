from dataclasses import dataclass, asdict
from pathlib import Path


@dataclass
class AppParams:
    rooms_path: Path
    students_path: Path
    save_path: Path


@dataclass
class Student:
    id_: int
    name: str
    room: int

    def asdict(self):
        result = asdict(self)
        result["id"] = result.pop("id_")
        return result


@dataclass
class Room:
    id_: int
    name: str
    students: list[Student]

    def asdict(self):
        result = asdict(self)
        result["id"] = result.pop("id_")

        for student in result["students"]:
            student["id"] = student.pop("id_")
        return result
