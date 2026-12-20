#----------------
#moduls operation: reminder should be calculate by using (%) - modulos operation
li = [3,4,5,6,7,8,9,12,15]
ans =0
for i in li:
    if i%3 == 0:
        ans = ans +1
print(ans) 

#---It should be divided by both 5 and 3
ans =0
for i in li:
    if i%3==0 and i%5==0:
        ans = ans +1
print(ans) 

#------- it should be divided by either ----
ans = 0
for i in li:
    if i%3 ==0 or i%5==0:
        ans = ans+1
print(ans)  