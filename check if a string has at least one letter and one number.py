s="geeks 2 for geeks"
l=any(c.isalpha() for c in s)
m=any(c.isdigit() for c in s)

if l and m:
    print("True")
else:
    print("false")