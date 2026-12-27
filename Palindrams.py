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
#range in reverse order: ranger(5,0,-1) --
for i in range(5,0,-1):
    print(i)
print("-------")       
#it prints output as :5,4,3,2,1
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

