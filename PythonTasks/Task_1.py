
import math
import sys

#1.1 --> Array_Functions

runs = list(map(int,input().split()))

print("Total Runs : ",sum(runs))
print("Highest Over : ",max(runs))
print("Lowest Over : ",min(runs))
print("Average per Over : ",sum(runs)/len(runs))
print("Maiden Over : ",runs.count(0))
print("Bytes Used : ",sys.getsizeof(runs))

#1.2 ---> Array_Surgery

elements = list(map(int,input().split()))

elements.append(60)
elements.insert(1,15)
elements.remove(30)
elements.pop(0)
elements.reverse()
elements[2:4] = elements[2:4][:: -1]
print(elements)

#1.3 --> Second Highest Scorer

arr = list(map(int,input().split()))

smax = -1
max = -1
for i in arr:
   if i > max :
      smax = max
      max = i

   elif i < max and i > smax :
      smax = i
   
if smax == -1:
   print("No Second Largest")
else:
   print("Second Largest : ",smax)

#1.4 --> Left Rotate By K

arr = list(map(int,input().split()))
k = int(input())

n = len(arr)
k = k%n

arr[0:k] = arr[0:k][:: -1]
arr[k:n] = arr[k:n][:: -1]
arr[0:n] = arr[0:n][:: -1]

print(arr)

# 1.5 ---> Merge Two Sorted Arrays

a = list(map(int,input().split()))
b = list(map(int,input().split()))

n = len(a)
m = len(b)

i = 0
j = 0
k = 0

c = [None]*(n+m)

while i < n and j < m :

    if a[i] <= b[j] :
        c[k] = a[i]
        k += 1
        i += 1
    else:
        c[k] = b[j]
        k += 1
        j += 1

while i < n :
    c[k] = a[i]
    k += 1
    i += 1
while j < m :
    c[k] = b[j]
    k += 1
    j += 1

print(c)