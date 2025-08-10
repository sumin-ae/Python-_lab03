# Input n numbers into a list
n = int(input("Enter how many numbers: "))
numbers = []

for i in range(n):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)

# a) Find max and min
max_num = max(numbers)
min_num = min(numbers)

# b) Sort list in ascending order
sorted_list = sorted(numbers)

# c) Remove duplicates
unique_list = list(set(sorted_list))

# Output
print("\n--- Using Built-in Functions ---")
print(f"Original list: {numbers}")
print(f"Maximum: {max_num}")
print(f"Minimum: {min_num}")
print(f"Sorted list: {sorted_list}")
print(f"List without duplicates: {unique_list}")
