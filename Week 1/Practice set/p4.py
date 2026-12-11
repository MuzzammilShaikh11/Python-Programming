"""
Count vowels and consonants in a string
"""
vowel = "aeiou"
alphabet = "abcdefghijklmnopqrstuvwxyz"
vowel_count = 0 
consonant_count = 0
string = str(input("Enter a string : "))
string = string.lower()
for i in string :
    if i not in alphabet :
        continue
    elif i in vowel :
        vowel_count = vowel_count + 1
    else :
        consonant_count = consonant_count + 1
print(f"Total number of vowels : {vowel_count}")
print(f"Total number of consonants :  {consonant_count}")