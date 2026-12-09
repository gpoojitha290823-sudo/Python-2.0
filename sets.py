### ----------------------------- Sets ------------------------------- ###

## 1. Creating a set

numbers = {10, 20, 30, 40, 50}

print(numbers)

# {50, 20, 40, 10, 30}



## 2. Duplicate values in sets

nums = {10, 20, 10, 30, 40, 30, 40}
print(nums)

# {40, 10, 20, 30}


## 3. Sets are unordered

colors = {"red", "orange", "brown"}
print(colors)

# {'red', 'brown', 'orange'}



## IMPORTANT:
# sets do not supporting indexing

fruits = {"orange", "mango", "grapes"}

#print(fruits[1])

# TypeError



### 4. Sets are mutable

## A. Adding Elements

fruits = {"blue berries", "mango", "banana"}

fruits.add("orange")
print(fruits)

# {'mango', 'blue berries', 'banana', 'orange'}

# Adding Multiple Elements

## B. update()

nums = {10, 20, 30}

nums.update([40, 50])
print(nums)

# {40, 10, 50, 20, 30}

# C. remove()

numbers = {10, 20, 30, 40}

numbers.remove(30)
print(numbers)

# {40, 10, 20}

## D. discard()

# Remove an element if it exists

numbers = {100, 200, 300}
numbers.discard(100)
print(numbers)

# {200, 300}

## E. pop()

numbers = {10, 20, 30}
x = numbers.pop()

print(x)
print(numbers)

# The removed element is not guaranteed to be a particular value.

# 10
# {20, 30}

## F. clear()

colors = {"black", "yellow", "orange"}
colors.clear()
print(colors)

# set()



### 5. Set operations

## A. Union( | )
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print(A | B)

# {40, 10, 50, 20, 60, 30}



## B. Intersection ( & )

A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print(A & B)



# {40, 30}



## C. Difference ( - )

A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print(A - B)

# {10, 20}


## D. Symmetric Difference ( ^ )

A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print(A ^ B)

# {10, 50, 20, 60}

### 6. Other useful Set Methods

# Method	                       Purpose
                      
# len()	                          Finds number of elements
# copy()	                      Creates a copy
# issubset()	                  Checks whether one set is a subset
# issuperset()	                  Checks whether one set is a superset
# isdisjoint()	                  Checks whether two sets have no common elements


### 7. Empty Set

a ={}
b = set()

print(type(a))
print(type(b))

# <class 'dict'>
#<class 'set'>

## IMPORTANT:
# {} creates an empty dictionary.
# set() creates an empty set.
 




