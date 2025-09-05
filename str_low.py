#Input: s = "ABCddE"
#Output: "abcdde"
#Explanation: A, B, C and E are converted to a, b, c and e thus all uppercase characters of the string converted to lowercase letter.

s=input("enter the str:")
s1=s.lower()
s1=s[::-1]
print("s1:",s1)