# '''
# '''
#7.1 -->Apply Twice
def apply_twice(fun,y,n):
    
    for i in range(n):
      y = fun(y)
    return y 
print(apply_twice(lambda x : x + 3,10,2))
print(apply_twice(str.upper, "hi",2) )

# #7.2 ---> Function composer
addone = lambda x:x+1
double = lambda x:x*2
def compose(addone,double):
   def f(x):
      return addone(double(x))
   return f
f = compose(addone,double)
print(f(5))

# #7.3 --->Menu Dispatch Table

dict ={"+":lambda x,y : x+y,
       "-":lambda x,y : x-y,
       "*":lambda x,y : x*y,
       "/" :lambda x,y : x/y
       }

def fun(op,x,y):
   if op in dict.keys():
      return dict[op](x,y)
   else:
      return f"Unknown Operator : {op}"
print(fun("+",10,3))
print(fun("/",10,3))
print(fun("%",10,3))
print(fun("*",10,3))

# 7.4 --->IPL Player Score
players = [
    {"name": "Kohli",   "runs": 741, "team": "RCB"},
    {"name": "Gill",    "runs": 890, "team": "GT"},
    {"name": "Rahul",   "runs": 616, "team": "LSG"},
    {"name": "Jaiswal", "runs": 625, "team": "RR"},
    {"name": "Samson",  "runs": 616, "team": "RR"},
]
sort_by_runs = sorted(players,key = lambda x : x["runs"])
#print(sort_by_runs)
for j in sort_by_runs:
        print(f"{j["name"]}  {j["runs"]}")

sort_teams_runs = sorted(players,key = lambda x : (x["team"],-x["runs"]))

for j in sort_teams_runs:
        print(f"{j["team"]} {j["name"]} {j["runs"]}")

sort_name_len = sorted(players,key = lambda x:(len(x["name"])))

for j in sort_name_len:
        print(f"{j["name"]}")


#7.5 -->Text Cleaning pipeLine
