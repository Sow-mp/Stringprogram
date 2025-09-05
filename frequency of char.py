# Input from user
text = input("Enter a string: ")

# Remove spaces if you don't want to count them
text = text.replace(" ", "")

print("Character frequencies:")

# Loop through each character and count
for char in sorted(set(text)):  # set() removes duplicates,
    # sorted() makes it ordered
    freq = text.count(char)     # count() is a string method
    print(f"{char} : {freq}")
