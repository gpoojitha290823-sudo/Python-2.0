###-------------------- Lists ----------------------###


## List syntax:

# list_name = [value1, value2, value3]

# Lists use square brackets [].
# Values are separated by commas.
# Lists can store multiple data types.




## Features of lists.

### 1. Orderd

colors = ["Blue", "Black", "Yellow", "Orange"]
print(colors)

# Output: ['Blue', 'Black', 'Yellow', 'Orange']

# 2. Mutable

numbers = [10, 20, 30, 40]
numbers[2] = 50
print(numbers)

# Output: [10, 20, 50, 40]

# Allows Duplicates

nums = [100, 200, 300, 100, 200]
print(nums)

# Output: [100, 200, 300, 100, 200]

# 4. Different Data Types

stu_info = ["Poojitha", 18, 90.5, True]
print(stu_info)

# Output: ['Poojitha', 18, 90.5, True]

# 5. Allows Empty Lists

my_list = []
print(my_list)

# Output: []





### 2. Accessing List Elements (Indexing)

fruits = ["Apple", "Banana", "Orange", "Grapes"]

print(fruits[0])
print(fruits[3])
print(fruits[-2])
print(fruits[-1])

### 3. Slicing in Lists

# Syntax:
# list_name[start:end]

# Example:

numbers = [10, 20, 30, 40]

print(numbers[2:4])

# Output: [30, 40]

nums = [10, 20, 30, 40, 50]

print(nums[ :4])
print(nums[1: ])
print(nums[ : ])
print(nums[ : :-1])

# Output: [10, 20, 30, 40]
        # [20, 30, 40, 50]
        # [10, 20, 30, 40, 50]
        # [50, 40, 30, 20, 10]




        

### 4. Updating List Elements

colors = ["Red", "Orange", "Brown", "Green"]
colors[1] = "Black"
print(colors)

# Output: ['Red', 'Black', 'Brown', 'Green']
