"""
Script: App to combine rooms and students data

Purpose:
    Reads JSON files containing rooms and students information,
    joins them so each room contains a list of its students,
    and saves the result in JSON or XML format.

Usage:
    python script_name.py -r ROOMS_FILE -s STUDENTS_FILE -S OUTPUT_FILE [-f {json,xml}]

Arguments:
    -r, --rooms      Path to the JSON file with rooms data
    -s, --students   Path to the JSON file with students data
    -S, --save       Path to save the combined output
    -f, --format     Output format: 'json' (default) or 'xml'

Example:
    python script_name.py -r rooms.json -s students.json -S output.json
    python script_name.py -r rooms.json -s students.json -S output.xml -f xml
"""
