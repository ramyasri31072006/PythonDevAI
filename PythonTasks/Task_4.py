import math

#4.1 --> factorial table

#4.2 --> Traling Zeros
def factorialZeros(n):
    cnt = 0
    x = 5
    while x <= n:
        cnt += int(n/x)
        x *= 5
    return cnt
print(factorialZeros(10))
print(factorialZeros(25))
print(factorialZeros(100))
print(factorialZeros(1000))

#4.3 ---> Permutations and Combinations

def nPr(n,r):
    if r > n :
            print(" r cannot be greater than n")
    else:
     res = 1
     for i in range(r):
        res = res * (n-i)
     print(res)
def nCr(n,r):
    if r > n :
        print(" r cannot be greater than n")
    else:
     res =1
     for i in range(r):
        res = res *(n-i)
        res = (int)(res/(i+1))
     print(res)

nPr(5,2)
nCr(5,2)
nCr(15,11)
nCr(52,5)
nCr(5, 7) 

# 4.4 ---> Computing e

for i in [5,10,20]:
    e = 0
    factorial = 1
    for j in range(i):
        if j > 0:
            factorial *= j
        e += 1/factorial
    difference = abs(e-math.e)

    print("Terms Used :",i)
    print("Computed e :", e)
    print("math.e     :", math.e)
    print("Difference :", difference)
    print()

#4.5 --> Input Validator
def compute_fac(x):
    fac = 1

    for i in range(1, x + 1):
        fac *= i

    print(fac)


def check_factorial(x):
    if isinstance(x, int):
        if x >= 0:
            compute_fac(x)
        else:
            print("Factorial is not defined for negative numbers")

    elif isinstance(x, float):
        print("Expected an integer, got a float")

    else:
        print("Expected an integer, got a string")


check_factorial(5)
check_factorial(0)
check_factorial(-3)
check_factorial(2.5)
check_factorial("five")