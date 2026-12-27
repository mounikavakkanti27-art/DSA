#palindrams
li=[2,3,8,7] 
for i in li:
    print(i)
print("--------")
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
print("----------")
#----------