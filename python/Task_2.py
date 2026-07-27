
# # 2.1 --> Swiggy Ordered Bill
def place_order(customer, *items, **charges):

    print("Customer : ",customer)

    n = len(items)

    print("Items Orderd : ", n)

    for i in range(n) :
        print(i+1,". ",items[i])

    print("Charges : ")
    for k , v in charges.items() :
        print(k ," : ",v)

place_order("Ravi","Biriyani","coke","Gulab Jamun",
             Delivery = 40 ,Gst = 25 , Discount = 50)


# #2.2 --> Flexible Calculator


def calculator(a, b, operator = "+"):
    if operator == "+" :
        print(a + b)
    elif operator == "-" :
        print(a-b)
    elif operator == "*":
        print(a*b)
    elif operator == "/":
        if b == 0 :
            print("Cannot divide by Zero")
        else :
            print(a/b)
    else:
        print("Unknown Operator ", operator)
        
calculator(10, 5)        
calculator(10, 5, "-")    
calculator(10, 5, "*")    
calculator(10, 0, "/")    
calculator(10, 5, "%") 

#2.3 --> Query_Builder
def build_query(**filters):
     url = ""
     for k, v in filters.items():
        url += f"{k}={v}&"
     url = url[:-1]
     return url
res = build_query(city = "Hyderabad",rating = 4,veg = True)
print(res)
res =build_query()
print (res)

#2.4 --> The Sshopping Cart Bug
def add_to_cart(item, cart=[]):
    cart.append(item)
    return cart

print(add_to_cart("pen"))
print(add_to_cart("book"))
print(add_to_cart("bag"))

# Buggy output:
# ['pen']
# ['pen', 'book']
# ['pen', 'book', 'bag']

'''
Buggy output occured Because of : cart = []
 
List is created only once when the first call was made
and this list is shared by all other calls

so all other calls except first call appending items to  previous items

so to avoid this trap use cart = None
Never use Mutables as default

'''

# 2.5 ---> Student Report Card
def report(name,*marks,**details):
 print("Name : ", name)
 for k,v in details.items():
   print(k ," : ",v)

 print("Marks : ",marks)
 total = sum(marks)
 print("Total : ",total)
 avg = total/len(marks)
 print("Average : ", avg)
 if avg >= 40 :
   print(" Result : PASS")
 else :
  print("Result : FAIL")

report("Priya", 85, 92, 78, 90, section="A", year=2)

#2.6 -->predict The Run 

def mystery(a, b=[], *c, **d):
    b.append(a)
    return a, b, c, d

print(mystery(1)) #1,[1],(),{}
print(mystery(2, [9])) # (2,[1,9,2],(),{}) X (2, [9, 2], (), {})
print(mystery(3)) # (3,[1,9,2,3],(),{}) X (3, [1, 3], (), {})
print(mystery(4, [7], 8, 9, x=10)) # (4,[7,4],(8,9),{'x' : 10})
