"""
Word Counter from Text File
Count number of wordss , lines and characters
"""

import os

file_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "MyFile.txt"
)

ptr = open(file_path, "r")
line_counter = 0 
word_counter = 0 
char_counter = 0
for line in ptr : 
    line_counter = line_counter + 1
    word_counter = word_counter + len(line.split())
    for word in line.split():
        char_counter = char_counter + len(word)

print(f"Total number of lines : {line_counter}")
print(f"Total number of words : {word_counter}")
print(f"Total number of characters : {char_counter}")