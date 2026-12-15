"""
JSON File Reader
Load json data and print formatted output
"""

import json
import os

file_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
   "MyData.json"
)

ptr = open(file_path, "r")
inp = json.load(ptr)
print("Student Details : ")
for key in inp:
    print(key + " : "+ inp[key])

