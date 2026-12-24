
# Number Pattern Printer

# Ask the user for a number between 1 and 20
while True:
    try:
        N = int(input("Enter a number between 1 and 20: "))
        if 1 <= N <= 20:
            break
        else:
            print("Invalid number. Please enter a number between 1 and 20.")
    except ValueError:
        print("Please enter a valid whole number.")

# Print a descending triangle of numbers
print("\nNumber Pattern:")

for row in range(1, N + 1):
    for num in range(N, row - 1, -1):
        print(num, end=" ")
    print()

# Print numbers that are not multiples of N
print("\nNumbers that are not multiples of", N, ":")

count = 0

for num in range(1, (N * 2) + 1):
    if num % N == 0:
        continue

    print(num)
    count += 1

    if count == 5:
        break
