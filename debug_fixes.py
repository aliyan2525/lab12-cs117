# Lab 12 - Task 5: Corrected versions

# A - syntax error: = assigns, == compares
total_gb = 5
available_gb = 5
if total_gb == available_gb:
    print("Equal")

# B - logic error: total was reset to 0 inside the loop, so only the last value survived
total = 0
for i in range(3):
    value = float(input("Value: "))
    total = total + value
print("Total:", total)

# C - control flow error: the input was never re-read inside the loop (infinite loop on bad input)
number = int(input("Positive number: "))
while number <= 0:
    print("Try again")
    number = int(input("Positive number: "))
print("Accepted:", number)
