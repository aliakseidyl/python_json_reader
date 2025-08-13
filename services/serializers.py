import json
from pathlib import Path
import xml.etree.ElementTree as ET
from xml.dom import minidom

from domain.entities import Room
from domain.serializers import AbstractSerializer



class JSONSerializer(AbstractSerializer):
    """Serialize data in JSON formats"""

    def serialize(self, data: list[Room], save_path: Path) -> None:
        with open(save_path, "w", encoding="utf-8") as file:
            json.dump([room.asdict() for room in data], file, indent=4)


class XMLSerializer(AbstractSerializer):
    """Serialize data in XML formats"""
    def serialize(self, data: list[Room], save_path: Path) -> None:
        root = ET.Element("rooms")

        for room in data:
            room_elem = ET.SubElement(root, "room")
            ET.SubElement(room_elem, "id").text = str(room.id_)
            ET.SubElement(room_elem, "name").text = room.name
            students_elem = ET.SubElement(room_elem, "students")
            for student in room.students:
                student_elem = ET.SubElement(students_elem, "student")
                ET.SubElement(student_elem, "id").text = str(student.id_)
                ET.SubElement(student_elem, "name").text = str(student.name)

        rough_string = ET.tostring(root, 'utf-8')
        reparsed = minidom.parseString(rough_string)
        formatted_xml = reparsed.toprettyxml(indent="\t")

        with open(save_path, "w", encoding="utf-8") as file:
            file.write(formatted_xml)
