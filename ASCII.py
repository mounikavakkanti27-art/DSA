#problem statement:
# Score of a String
# You are given a string s. The score of a string is defined as the sum of the absolute difference between the ASCII values of adjacent characters.
# Return the score of s.

# Example 1:
# Input: s = "hello"
# Output: 13
# Explanation:
# The ASCII values of the characters in s are: 'h' = 104, 'e' = 101, 'l' = 108, 'o' = 111. So, the score of s would be |104 - 101| + |101 - 108| + |108 - 108| + |108 - 111| = 3 + 7 + 0 + 3 = 13.


#EXAMPLE_2:
# Input: s = "zaz"
# Output: 50
# Explanation:
# The ASCII values of the characters in s are: 'z' = 122, 'a' = 97. So, the score of s would be |122 - 97| + |97 - 122| = 25 + 25 = 50.

# Constraints:
# 2 <= s.length <= 100
# s consists only of lowercase English letters.
#-------------------------------
#----Here needs to cancentrate on below values-----
#Adjucent Values in  String: 
#in the string "HELLOW"----"(H,E)"- adjucent values, "(E,L)"-- are adjucent characters, "(L,L)"-- adjacent charecters, "(L,O)"-- are adjucent characters, "(O,W)"-- are adjucent characters.
#----Diffrence between adjacent charecters :
#(H-E), or (E-L), or (L-L), (O-W) -- diffrence between adjacent charecters.
#----Absolute Differance: Absolute diffrence use the Syntax of ("||"") - It always gives output as +ve value.
#|H-E| , |E-L|, |L-L|,|L-O|,|O-W|
#-----ASCII Values:As per (American Standard coding for Information Interchange) for every charector in the keybord is assigned with value, those called ASCII values
#To Call an ASCII value in Python using the keyword [ord()- it helps to call the ascii values.]

ma= "a"
ba= 'b'
print(ord(ma))
print(ord(ba))
#writing code for absolute diffrence:
#for absolute difference using the keyword ABS()-- this methods helps to create qabsolute diffrence between two values.
print(abs(5-10 )) #it always gives +ve values as outputs.


class solution:
    def scoreOfString(self, s:str)->int:
        ans = 0
        for i in range(len(s)-1):
            ans = ans + abs(ord(s[i+1])-ord(s[i]))
        print(ans)        
obj= solution()
obj.scoreOfString("hello")
#NOTE IMP: If I write code in the leetcode, make sure I should not print the final output, only needs to retrun in the print statemnt.

#In leetcode , expects your function to GIVE BACK an ANSWER, NOT just Display it On Screen.Hence using RETURN statement.
