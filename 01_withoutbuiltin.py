# Input n numbers into a list
n = int(input("Enter how many numbers: "))
numbers = []

for i in range(n):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)

# a) Find max and min manually
max_num = numbers[0]
min_num = numbers[0]

for num in numbers:
    if num > max_num:
        max_num = num
    if num < min_num:
        min_num = num

# b) Sort list (ascending) using bubble sort
sorted_list = numbers.copy()
for i in range(len(sorted_list)):
    for j in range(0, len(sorted_list)-i-1):
        if sorted_list[j] > sorted_list[j+1]:
            sorted_list[j], sorted_list[j+1] = sorted_list[j+1], sorted_list[j]

# c) Remove duplicates manually
unique_list = []
for num in sorted_list:
    if num not in unique_list:
        unique_list.append(num)

# Output
print("\n--- Without Built-in Functions ---")
print(f"Original list: {numbers}")
print(f"Maximum: {max_num}")
print(f"Minimum: {min_num}")
print(f"Sorted list: {sorted_list}")
print(f"List without duplicates: {unique_list}")
