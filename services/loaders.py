import json
from pathlib import Path
from domain.entities import Room, Student
from domain.loaders import AbstractLoader


class JSONLoader(AbstractLoader):
    """Load JSON files"""

    def __init__(self, filepath: Path):
        self.filepath = filepath

    def load(self) -> list[Room | Student]:
        with open(self.filepath, "r", encoding="utf-8") as file:
            return json.load(file)
