s="pyhton programming"

v = {'a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'}

c=sum(1 for ch in s if ch in v)
print("count:",c)

# Count Number of Vowels using Sets in Given String - Python

s = "Set operations in Python"
vowels = {'a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'}
c = sum(s.count(v) for v in set(s) & vowels)

print("Number of vowels:", c)

s="hello"
v={"a","e","i","o","u"}
res=sum(1 for ch in s if ch in v)
print(res)