s="hi how"
res=" ".join(s.split() [::-1])
print(res)

# Find all close matches of input string from a list

s = ["Lion", "Li", "Tiger", "Tig"]
a = "Lion"

# Iterate through each string in the list
for string in s:
    if string.startswith(a) or a.startswith(string):
        print(string, end=" ")