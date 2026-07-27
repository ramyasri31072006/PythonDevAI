'''
'''
#8.1 --> One-Linear Pack
is_even = lambda x : x%2 == 0
print(is_even(10))
is_leap = lambda x :(x%400 == 0) or (x%4 == 0 and x%100 != 0)
print(is_leap(2024))
reverse = lambda x : x[:: -1]
print(reverse("Ramya"))

#8.2 -->Grade Machine
grade = lambda x: (
    "A" if x > 90
    else "B" if 75 <= x <= 90
    else "C" if 60 <= x < 75
    else "D" if 40 <= x < 60
    else "F"
)
grade(95)  
grade(80)  
grade(65)  
grade(40)  

#8.3 -->Case Insensitve Sort
word = ["banana", "Apple", "cherry", "Date"]
result = sorted(word,key= lambda x : x.lower())
print(result)