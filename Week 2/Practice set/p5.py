"""
Sort a list using sort and lambda key
"""

l = list()

n = int(input("Enter number of items : "))
for i in range(n):
    try:
        l.append(int(input("ENnter an item : ")))
    except:
        print("Enter a valid item")
l.sort(key = lambda x : x%10)
print(l)