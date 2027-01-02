print("Thank you!!")

#variables
right = "boy"
left = "girl"
x = 5 #variable representation showing in the UI

#if class. (if-elif-else)
if right == "boy":
    print("Go right!")
elif left == "girl":
    print("Go left!")
else:
    print("Stright!")

#----------             
first =1
second =2
print(first + second)

#------- Arrays representation
a = [4,6,8,9,3]
print(a[0])
print(a[1])
#-----------
#legth of the array:
n = len(a)
#-------
#range - represents values in the flow based
print("range values comes from 0 to n-1 ")
print("range(2,5)- means 2,3,4 it won't include 5.")
print("range values should flow with gaps: range(2,2,7)--2,4,6")
#-----For loop
#for loop to. call everything in the order
for i in range(n):
    print(i) 
#------Types of arrays:
print("Types od arrays: LIST, TUPLE, SET, DICT")
print("""
LIST: is collection which is ordered and changable.Allow duplicates.
TUPLE: is collection which is ordered and unchagable.Allow Duplicate members.
SET: is collection which is unordered, unchangable, and unindexed.No Duplicate members.
DICTIONARY: Is collection which is ordered, and changable, No Duplicate members.
""")

print("""
	  Odered	Changeable	Allow-Duplicates
LIST	Y	       Y	           Y
TUPLE	Y	       N	           Y
SET   	N	       N	           N
DICT	Y	       Y	           N
""")
#---------------------------------
#FOR LOOP END TO END clarification:
li = [1,3,5,6,7,8]
n= len(li)

#for with display values directly:
for i in li:
    print(i) #HERE values display what ever in the list directly

for i in range(n):
    print(i)    #print indexes of the list

for i in range(n):
    print(li[i])   #print valies in the list using array

for i, value in enumerate(li):
    print(i,value)  #enumerate() helps to print both INDEXES and VALUES
    # i -represents INDEX and VALUE -represents - VALUE in the LIST
#-----------
print("Boolean values always starts with Capital Letters")
a= True
b= False
print(a)
print(b)

if a:
    print("It's True!")
elif b:
    print("It's False!")  
else:
    print("It's Empty!")      

#------
# Difference Between 5//2 and 5/2: (5//2==2) and 5/2=2.5
c = 5//2
d = 5/2
print(c)
print(d)
#----------

#continue and break statements for for loop

#Break statement
for i in range(5): #0,1,2,3
    if i ==2:
        break
print("It will stop at the number and dont display next numbers") 
#output is: 0,1

#-------Continiue-----
# Continue will skip only that number and  display reaming all numbers continously! 
for i in range(4): #0,1,2,3
    if i==2:
        continue
print("Continue will skip only that particualr value and display all values on the screen execpt that number!")
#output is : 0,1,3,4

#-------Absolute Values-----
#for displaying absolute values I am using method called ABS()
a=-5
print(abs(a)) #abs() method helps to display on the screen

#------ASCII Values dsiplying using
# to calculate the ASCII values using tye keyword- ORD()
b="B"
print(ord(b))
print(abs(ord(b)))