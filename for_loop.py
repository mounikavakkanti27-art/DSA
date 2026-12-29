#for loop usage:

#add all the values in the list using FOR loop.
li =[12,5,7,8,9]
n = len(li)
ans = 0
for i in li:
    ans = ans +i
print(ans) # ir prints only single value ...bcz adds all the values in the for loop and then print independent values

ans= 0
for i in li:
    ans = ans + i
    print(ans) #it prints values at the every step of count

#Count how many similar values like number of 1's , number 5's etc
li = [2,1,1,1,4,4,3,5,5,1,2,2]
ans =0
n = len(li)
for i in li:
    if i ==1:
        ans = ans+1    
        print(ans) #it print's each and e ery count in upgrade level

#Count how many similar values like number of 1's , number 5's etc
li = [2,1,1,1,4,4,3,5,5,1,2,2]
ans =0
n = len(li)
for i in li:
    if i ==1:
        ans = ans+1    
print(ans) #it print's each and e ery count in upgrade level        

#print the values count in the single values all at a time
one = 0
four = 0
five = 0
two = 0
for i in li:
    if i == 1:
        one = one + 1
    elif i == 4:
        four = four + 1
    elif i ==2:
        two = two + 1    
    elif i == 5:
        five = five + 1

print("One value:", one) 
print("Two value:", two)
print("Four value:", four)
print("Five value:", five)
#------------------------

