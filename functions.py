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
Functions(4,"SAI")
Functions(5,"Sontineni")

#------Functional calling----
def fun(n):
    print("calling vars")
    return n+8  #it adds valu with return statement
match = fun(5)
print(match)

#-----
def data(n):
    #return n+"mounika". -- It will through an error , because cont add number and string
    return str(n)+" mounika"
a=data(30)
print(a)
#Note: You wanted to print the return statement details: Has to use print while calling the function.
#if you wanted to print the print the print statements in the function , then Again adding in the print means , it will Display NONE
#----------
#------tables printing-----------
def table(n):
    for i in range(1,11):
        #print(str(n)+"*"+str(i)+"="+str(n*i))
        print(f"{n}*{i}={n*i}")
table(4)        

