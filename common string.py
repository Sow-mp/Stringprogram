from filecmp import cmp

str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

# Convert both strings to sets to find common characters
common_chars = set(str1) & set(str2)# intersect operation
# Remove spaces if needed

# common_chars.discard(' ')
print("Common characters:", ''.join(common_chars))

list1, list2 = [123, 'xyz'], [456, 'abc']
#print(cmp(list1, list2))
#You're using the built-in filecmp.cmp()
# function by mistake, which is used for
# comparing files, not strings or lists.


#print(cmp(list2, list1))





























