str=input("enter the string")
str1=input("enter the string")

def merge_str(str,str1):
    res=" "
    i=0
    while(i<len(str) or i<len(str1)):
        if i<len(str):
            res+=str[i]

        if i<len(str1):
            res+=str1[i]
        i=i+1
    return res


print(merge_str(str,str1))



str=input("enter the str")
str1=input("enter the str1")

def merge_str(str,str1):
       res=" "
       i = 0

       while(i<len(str) or i<len(str1)):
          if i<len(str):
             res+=str[i]
          if i<len(str1):
              res += str1[i]
          i=i+1
       return res

print(merge_str(str,str1))