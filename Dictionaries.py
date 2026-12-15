###------------------- Dictionaries -------------------###

## 1. Create a dictionary

student = {
    "name" : "Poojitha",
    "age" : 18,
    "college": "RGM"
}

print(student)

# {'name': 'Poojitha', 'age': 18, 'college': 'RGM'}

##    key                value

#     name               Poojitha
#     age                18
#     college            RGM


## 2. Accessing dictionary elements

stu_info = {
    "name" : "Yogitha",
    "age" : 18,
    "course" : "CSE"
}

print(stu_info["age"])
print(stu_info["name"])

# 18
# Yogitha

# Note: Dictionaries use keys instead of indexes


## 3. Adding elements

car = {
    "brand" : "tata",
    "color" : "grey"
}

car["model"] = "nexon"

print(car)

# {'brand': 'tata', 'color': 'grey', 'model': 'nexon'}


## 4. Updating elements

student = {
    "name" : "Poojitha",
    "age" : 18
}

student["age"] = 19
print(student)

# {'name': 'Poojitha', 'age': 19}

## 5. Removing elements

# A. Using pop():

car = {
    "brand" : "lamborghini",
    "model" : "urus",
    "color" : "yellow"
}

car.pop("color")
print(car)

# {'brand': 'lamborghini', 'model': 'urus'}

# B. Using del

del car["model"]
print(car)

# {'brand': 'lamborghini'}




# Method	            Purpose
#             
# keys()	            Returns all keys
# values()	            Returns all values
# items()	            Returns key-value pairs
# get()	                Gets a value using a key
# update()	            Updates or adds elements
# pop()	                Removes a specified key
# clear()	            Removes all elements
# copy()	            Creates a copy


student = {
    "name" : "salam",
    "age"  : 19,
    "city" : "ndy"
}

print(student.keys())
print(student.values())
print(student.items())
print(student.get("city"))


# dict_keys(['name', 'age', 'city'])
# dict_values(['salam', 19, 'ndy'])
# dict_items([('name', 'salam'), ('age', 19), ('city', 'ndy')])
# ndy




## 7. Looping through dictionaries

# A. printing keys
student = {
    "name" : "pramod",
    "age" : 19,
    "city" : "ndy"
}

for key in student:
    print(key)

# name
# age
# city

# B. printing values

for value in student.values():
    print(value)

# pramod
# 19
# ndy

# C. printing keys and values

for key_value in student.items():
    print(key_value)

# ('name', 'pramod')
# ('age', 19)
# ('city', 'ndy')


### Practice programs

# 1. Create a dictionary containing your name, age and college.
# 2. Print only the name from the dictionary.
# 3. Add your branch to the dictionary.
# 4. Update your age.
# 5. Remove one key from the dictionary.
# 6. Print all keys and values using a loop.


stu_info = {
    "name" : "Poojitha",
    "age" : 18,
    "college" : "RGM"
}

print(stu_info["name"])

stu_info["branch"] = "CSE"
print(stu_info)

stu_info["age"] = 19
print(stu_info)

stu_info.pop("college")
print(stu_info)

for key, value in stu_info.items():
    print(key,":" ,value)


# Poojitha
# {'name': 'Poojitha', 'age': 18, 'college': 'RGM', 'branch': 'CSE'}
# {'name': 'Poojitha', 'age': 19, 'college': 'RGM', 'branch': 'CSE'}
# {'name': 'Poojitha', 'age': 19, 'branch': 'CSE'}
# name : Poojitha
# age : 19
# branch : CSE