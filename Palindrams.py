#palindrams
li=[2,3,8,7] 
for i in li:
    print(i)
print("------")
#string
s = "abcd"   
for i in s:
    print(i) 
print("------")    
#range(starting, ending, range-diff) -- 0,5,2 Ans:0,2,3
#range in reverse order: ranger(5,0,-1) --5,4,3,2,1
for i in range(5,0,-1):
    print(i)
#it prints output as :5,4,3,2,1    
print("-------")       
ans=""
for i in range(len(s)-1,-1,-1):
    ans= ans+s[i]
print(ans) 
#it prints values from :5,4,3,2,1,0    
print("-------")
#----------
#palindram check
s="abcd"
rev=""
for i in range(len(s)-1,-1,-1):
    rev=rev+s[i]
if rev == s:
   print("Yes, it's a palindram!")
else:
    print("No, it's not a palindram!")   
print("--------")
#----------  
str = "abba"
reverse=""
for i in range(len(str)-1,-1,-1):
    reverse = reverse+str[i]

#Boolean values always Starts with capital Letters
print("Boolean values always Starts with capital Letters!")    
a=True
b=False
print(a,b)

#---------------
print("Palindram with let time complexity!")
print("""
complexity values from 0->5, and 10->6
Values always comming as : (0,9),(1,8),(2,7),(3,6),(4,5))
""")

str = "abcba"
a = len(str)//2
mu = a*2
valid = True
for i in range(a):
    l=str[i]
    r=str[mu-1-i]
    print(l,r)
    if l==r:
        valid = False
if valid:
    print("Yes it's a valindram!")
else:
    print("No, it's not a valindram!")    
#------------
#             
