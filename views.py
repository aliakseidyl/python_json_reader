import argparse


def parse_args():
    """Parce commandline arguments for combining data from students and rooms files"""
    parser = argparse.ArgumentParser(
        description="Combine data from rooms and student files"
    )
    parser.add_argument(
        "-r", "--rooms",
        required=True,
        help="path to rooms file"
        )
    parser.add_argument(
        "-s", "--students",
        required=True,
        help="path to student file"
        )
    parser.add_argument(
        "-S", "--save",
        required=True,
        help="path to save the output file"
    )
    parser.add_argument(
        "-f",
        "--format",
        choices=["json", "xml"],
        default="json",
        help="format for saving data, json is default",
    )

    return parser.parse_args()
