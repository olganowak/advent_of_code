numbers = []

with open("input.txt", "r") as file:
    for line in file:
        numbers.append(int(line.strip()))

# Count the occurrences of each number
num_counts = {}

for num in numbers:
    num_counts[num] = num_counts.get(num, 0) + 1

# Get the three most frequent numbers
three_max = sorted(num_counts, key=num_counts.get, reverse=True)[:3]

# Calculate the product
result = 1

for num in three_max:
    result *= num

print("Result 1:", result)

three_min = sorted(num_counts, key=num_counts.get)[:3]

result2 = 1
for num in three_min:
    result2 *= num

print("Result 2:", result2)
