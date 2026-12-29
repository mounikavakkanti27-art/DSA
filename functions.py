#functions in python represents values 
n=3
s="Mounika"
for i in range(n):
    print(s)

#---here  
n1=4
s2="Vakkanti"
for i in range(n1):
    print(s2)   
#--Here to run the for loop for each and every time running is not possible, because  take lot of space.
#To avoid this needs to use functions.
def kabali():
    print("I am using functions!")

kabali()  
print("I am Mounika")  
#here first displayes first with in functions, and then values display after method

#WHAT ever the values in the values in the functional calling , those many times values running in the functions
#functional representioan:
#def -mandetory keyword
#Name(n) --Name is the name of the Function, that should define here
# n -- represents the number of values should display in the number of calling
# at the end needs to call method mandetorily
def Name(n):
    for i in range(n):
        print("Mounika")
Name(5)    

#define functions and needs to call number of times and value as well
def Functions(n,s):
    for i in range(n):
        print(s)
Functions(3,"Vakkanti")        