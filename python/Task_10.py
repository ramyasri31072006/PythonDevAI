''' 
'''
from functools import reduce 

#10.1 -->Map Warm-Ups

numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x**2, numbers))
print(squares)

names = ["ravi", "priya"]
upper_names = list(map(str.upper, names))
print(upper_names)

#10.2-->Temperature Converter 
# celis = [0, 25, 37, 100, -40]
# faren = list(map(lambda x : (x * (9/5)) + 32), celis)
# print(faren)

#10.3-->Two Lists at Once 
names = ["Ravi", "Priya", "Kiran"]
marks = [78, 92, 45]
result = list(map(lambda name, mark: f"{name}: {mark}", names, marks))
print(result)


#10.4-->Reduce Warm-Ups

numbers = [3, 7, 2, 9, 4]
maximum = reduce(lambda x,y : x if x > y else y,numbers)
print(maximum)

#Join
words = ["Python", "is", "powerful"]
sentence = reduce(lambda x, y: x + " " + y, words)
print(sentence)

words = ["hi", "python", "is"]
longest = reduce(lambda x, y: x if len(x) > len(y) else y, words)
print(longest)


#10.6 The Full Pipeline

sales = [
    {"product": "Laptop",   "price": 55000, "qty": 3,  "region": "South"},
    {"product": "Mouse",    "price": 500,   "qty": 20, "region": "North"},
    {"product": "Monitor",  "price": 12000, "qty": 5,  "region": "South"},
    {"product": "Keyboard", "price": 1500,  "qty": 12, "region": "South"},
    {"product": "Printer",  "price": 8000,  "qty": 2,  "region": "North"},
]

# South revenue
south = filter(lambda x: x["region"] == "South", sales)
south_revenue = map(lambda x: x["price"] * x["qty"], south)
south_total = reduce(lambda x, y: x + y, south_revenue)

# North revenue
north = filter(lambda x: x["region"] == "North", sales)
north_revenue = map(lambda x: x["price"] * x["qty"], north)
north_total = reduce(lambda x, y: x + y, north_revenue)

print(f"Total South revenue: Rs {south_total:,}")
print(f"Total North revenue: Rs {north_total:,}")