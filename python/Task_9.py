'''
'''
#Filter Warm-Ups 

result = list(filter(lambda x : x % 7 == 0,range(51)))
print(result)

str = ["hi", "python", "is", "great", "ok"]
result = list(filter(lambda x : len(x) > 4, str))
print(result)

words = ["madam", "python", "level", "code", "radar"]
palindromes =list(filter(lambda x : x == x[:: -1],words))
print(palindromes)

#9.2 Clean the Junk
data = [0, 1, "", "hello", None, [], [1, 2], False, True, 0.0, "0"]
cleaned = list(filter(None,data))
print(cleaned)

#filtere(None,iteratable) removes the falsy values.
#here "0" is an non empty string so it keeps value wheareas
#0 is an integer with value zero. which is falsy


#9.3 Above Average Students
students = [
    {"name": "Ravi",   "marks": 78},
    {"name": "Priya",  "marks": 92},
    {"name": "Kiran",  "marks": 45},
    {"name": "Divya",  "marks": 88},
    {"name": "Suresh", "marks": 61},
]

Avg = sum(i["marks"] for i in students)/len(students)
Above_stu = list(filter(lambda x : x["marks"] > Avg, students))
print(Above_stu)

#9.4 Prime Filter 
def is_prime(n):
    # A regular function is better than a lambda because
    # checking for a prime number requires multiple steps,
    # and lambda functions are intended for simple one-line expressions.
    if n < 2:
        return False

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False

    return True


primes = list(filter(is_prime, range(1, 51)))

print(primes)

#9.5 The Exhaustion Trap 

# result = filter(lambda x: x > 3, [1, 2, 3, 4, 5])
# print(list(result))
# print(list(result))
# Output:
# [4, 5]
# []

# filter() returns a filter object, not a list.
# A filter object is an iterator, which means it can be used only once.
# When you call list(result) the first time,
# Python reads all the matching values (4 and 5) and the iterator becomes empty.
# So, when you call list(result) again, there are no values left to read, 
# and it returns an empty list [].
# If you want to use the filtered values multiple times,
# convert the filter object to a list once and store it.

result = list(filter(lambda x: x > 3, [1, 2, 3, 4, 5]))

print(result)
print(result)