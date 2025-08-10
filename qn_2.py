# Input first list
n1 = int(input("Enter number of elements in first list: "))
list1 = []
for i in range(n1):
    num = int(input(f"Enter element {i+1} for list1: "))
    list1.append(num)

# Input second list
n2 = int(input("Enter number of elements in second list: "))
list2 = []
for i in range(n2):
    num = int(input(f"Enter element {i+1} for list2: "))
    list2.append(num)

# Find common elements
common_elements = set(list1) & set(list2)

# Merge lists
merged_list = list1 + list2

# Remove common elements
final_list = [x for x in merged_list if x not in common_elements]

# Output
print("\nFirst list:", list1)
print("Second list:", list2)
print("Common elements:", list(common_elements))
print("Merged list without common elements:", final_list)
