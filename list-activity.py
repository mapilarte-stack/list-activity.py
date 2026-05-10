# Activity 1: Create a List
# Task: Create a list of 3 fruits and print it
fruits = ["apple", "banana", "cherry"]
print(fruits)

# Activity 2: Access Items
fruits = ["apple", "banana", "cherry"]
# Print first item
print(fruits[0])
# Print last item
print(fruits[-1])

# Activity 3: List Length
# Task: Print how many items are in the list
colors = ["red", "blue", "green", "yellow"]
print(len(colors))        

# Activity 4: Change Item
# Task: Replace "banana" with "orange"
fruits = ["apple", "banana", "cherry"]
fruits[1] = "orange"
print(fruits)

# Activity 5: Add Items
# Task: Add "mango" and Insert "grape" at index 1
fruits = ["apple", "banana"]
fruits.append("mango")
fruits.insert(1, "grape")
print(fruits)

# Activity 6: Remove Items
# Task: Remove "banana" and Remove last item
fruits = ["apple", "banana", "cherry"]
fruits.remove("banana")
fruits.pop()
print(fruits)

# Activity 7: For Loop
# Task: Print each item
animals = ["dog", "cat", "bird"]
for x in animals:
    print(x)

# Activity 8: With Index
# Task: Print index and value
numbers = [10, 20, 30]
for i in range(len(numbers)):
    print(f"{i}: {numbers[i]}")

    # Activity 9: Check if Item Exists
fruits = ["apple", "banana", "cherry"]
# Check if "banana" is in the list
if "banana" in fruits:
    print("Yes, banana is in the list")

# Activity 10: Sorting
numbers = [5, 2, 9, 1]
# Sort ascending
numbers.sort()
print("Ascending:", numbers)
# Sort descending
numbers.sort(reverse=True)
print("Descending:", numbers)

# Activity 11: Copy List
# Create a copy of list1 into list2
list1 = ["a", "b", "c"]
list2 = list1.copy()
print(list2)

