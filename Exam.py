# This is a test

import json
import csv
from pathlib import Path

student = {
    "name": "Ali",
    "age": 20,
    "score": 18.5
}

with open(Path(__file__).with_name("Example.json"), "w") as json_file : 

    json.dump(student, json_file, indent=4)

with open(Path(__file__).with_name("Example.json"), "r") as json_file1 : 

    file_ = json.load(json_file1)

    read_reult = file_["score"]


print(read_reult)