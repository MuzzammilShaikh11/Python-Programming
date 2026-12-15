"""
Word Counter from Text File
Count number of wordss , lines and characters
"""

import os
import string

file_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "para.txt"
)

with open(file_path, "r") as file:
    inp = file.read()

word_coach = dict()

inp = inp.translate(str.maketrans("","",string.punctuation))
for word in inp.split():
    if word in word_coach :
        word_coach[word] += 1
    else :
        word_coach[word] = 1


for key in word_coach :
    print(f"{key}  : {word_coach[key]} "+word_coach[key]*"🟩")