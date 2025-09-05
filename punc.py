#from string import punctuation

punctuation="?/.,&*()%$#@!"
no_pu=" "
str=input("enter the string:")
for char in str:
    if char not in punctuation:
        no_pu+=char
print("no_pu:",no_pu)

import random

# generate a 4-digit pin
pin = random.randint(1000, 9999)

print("Your Random PIN is:", pin)
