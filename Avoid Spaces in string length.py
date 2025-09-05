s="hi how"
res=len(s.replace(" ",""))
print(res)

s = "geeks for geeks"
res = 0
for c in s:
    if c != " ":
        res += 1
print(res)


