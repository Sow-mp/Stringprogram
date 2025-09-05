s = "Geeks,forGeeks! 123."
res ="".join([char for char in s if char.isalnum()])
print(res)