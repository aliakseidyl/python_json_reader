from domain.entities import AppParams
from services.apps import App
from services.joiners import RoomStudentsJoiner
from services.serializers import JSONSerializer, XMLSerializer
from services.loaders import JSONLoader
from views import parse_args


def main():
    args = parse_args()

    if args.format == "json":
        serializer = JSONSerializer
    else:
        serializer = XMLSerializer

    app = App(
        JSONLoader,
        RoomStudentsJoiner,
        serializer,
        AppParams(rooms_path=args.rooms, students_path=args.students, save_path=args.save)
    )
    app.run()


if __name__ == "__main__":
    main()
