#Part 1 - calculate the factorial of a given number
#Part 2 - find the no of trailing zeros in that factorial

n = int(input("Enter a number: "))

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)

def factorialTrailingZeros(n):
    fact = factorial(n)
    count = 0
    while fact % 10 == 0:
        count +=1
        fact = fact//10

    return count

print("Factorial is:",factorial(n))
print("Trailing Zero is:",factorialTrailingZeros(n))