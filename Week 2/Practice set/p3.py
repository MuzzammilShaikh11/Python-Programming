"""
Use nested loops to print a pattern
"""

l = 7*" "

for i in range(7):
    t = list(l)
    t[i] = t[7-i-1] = "*"
    t = "".join(t)
    print(t)
    