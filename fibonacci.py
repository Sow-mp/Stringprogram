n=int(input("enter the number"))
a=0
b=1
print(a,b,end=" ")
for _ in range(n):
    next_term=a+b
    print(next_term,end=" ")
    a,b=b,next_term
print()

# Fibonacci numbers in a given range

start = int(input("Enter the start number: "))
end = int(input("Enter the end number: "))

a, b = 0, 1
print(f"Fibonacci numbers between {start} and {end} are:")

while a <= end:  # Generate until the 'end' number
    if a >= start:  # Only print if within range
      print(a)
    a, b = b, a + b  # Move to next Fibonacci number
