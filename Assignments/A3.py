"""
Even , odd and prime number checker
"""

def isEvenOdd(num) :
    if num % 2 == 0 :
        return True
    else :
        return False

def isPrime(num) :
    i = 2
    while i < num :
        if num % i == 0 :
            return False
        i = i + 1
    return True

num = int(input("Enter a number : "))
if isEvenOdd(num) : 
    print("Number is even")
else :
    print("Number is odd")
if isPrime(num) : 
    print("Number is prime")
else :
    print("Number is not prime")