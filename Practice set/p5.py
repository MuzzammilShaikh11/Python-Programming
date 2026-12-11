"""
Print fibonacci sequence upto n terms
"""

def fib(num) :
    if num == 0 :
        return 0
    if num == 1 :
        return 1
    return fib(num-1)+fib(num-2)

n = int(input("Enter a number : "))
print(f"Fibonacci numbers upto {n}th term : ")
for i in range(n):
    print(fib(i) , end=" ")
