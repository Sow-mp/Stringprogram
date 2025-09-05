s="geEksforEeks"
r=" "
seen=set()

for ch in s:
    if ch not in seen:
        r+=ch
        seen.add(ch)
print(r
      )

str=input("enter the string")
res=str[::-1]
if str==res:
      print("palindrome ")
else:
      print(" not palindrome")
