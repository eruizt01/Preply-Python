'''
Create a tuple with 4 names. 
print the first and last names
Try to change the second name and observe what happens.
Explain what you observed

""" '''

names = ("John", "Mike", "Anna", "Dean")
print(names[0],names[-1])
# names[1] = "Eric"

''' """
Give examples of mutable and immutable data types in Python.


Mutability/ Immutability in Python 

Objects that can be changed after creation are mutable 
- lists
- dictionaries
- sets
- bytearray

Immutable objects

- int
- float
- str
- tuple
- bool
- bytes

'''


'''
Create a nested tuple of 2 tuples, each containing 2 names.
Create a single element tuple with a single name and show type of the variable
Pack 3 names into a tuple and unpack them into 3 variables.
'''
""" 
name_tuple = (("John", "Mike"),("Anna","Kathy"))
single_element = ("Dean",)
print(type(single_element))

fruits = 'apples','oranges','pears'
print(type(fruits))

three_names = ("Kate", "Ming", "Alice")
name1, name2, name3 = three_names

name = 'Gene'
info = 'Adam', 25, 98.8, False
name, age, body_temperature,is_student = info
 """



# a = 1*3 
# print(a)
# b= (1*3)+

# print(b)


#There is a program that makes use of 7 days of the week 
# days = ('Mon','Tue','Wed','Thu','Fri','Sat','Sun')

# days.remove('Mon')


# if days[0]=='Mon':
#     print("Its the first day of the week. this is your timetable...")  """


'''
Create a simple program to store information about vehicles 
All vehicles have a make, model, year and color.
Vehicles should be stored in a list

create a simple prgoram to get this information fromo the user and store it 
in the list. 

the program should display the full list everytime a new vehicle is added in the below format

make: <make>, model: <model>, year: <year>, color: <color>


the program should only end if the user enters 'exit' as the make of the vehicle.

'''
""" 
vehicles = [
    ('toyota','camry',2020,'red'),
    ('honda','civic',2019,'blue'),
    ('ford','mustang',2021,'black')
    ]
 """

# vehicles = []

# while True:
#     make = input("Enter maker of your car")
#     if make == "exit":
#         break
#     model = input("Enter model of your car")
#     year = input("Enter year of your car")
#     color = input("Enter color of your car")

#     vehicle = (make, model, year, color)
#     vehicles.append(vehicle)
    
#     print("Make, Model, Year, Color")
#     print("--------------------------")
#     for v in vehicles:
#         print(v)
 
'''
create two tuples (one with 1,2 and the other with 3,4). add them together
slice the first three elements from this tuple
'''
    
nums = (5,3,56,43,5,3,5,3,5,2)

new_nums = nums[:3:]

tuple_1 = (1, 2)
tuple_2 = (3, 4)

tuple_3 = tuple_1 + tuple_2

'''
slicing 

works with lists, strings, tuples
a form of indexing
cutting out pieces of already existing collections

list_name[start:end:step_size]

start = starting point (default 0)
end = one before the last element (last element)
step size = how consecutive the elements are (default 1)
'''


# fruits = ['Apples','Oranges','Kiwi','Jack Fruit','Durian'] 
#             #  0         1        2      3

# print(fruits[0:3])
# print(fruits[::2])

#MEMBERSHIP TESTING
# if 10 in nums: 
#     print("10 is in there")

# target = 'Apples'
# if fruits.count(target) > 0:
#     print("Apple exists")

# try:
#     my_list.index(target)
#     print("Element exists")
# except ValueError:
#     print("Element does not exist")

# exists = any(item == target for item in my_list)
# print(exists)  # True

    
#TUPLE REPETION
# first_names=('hi',) 
# print(first_names*10)


#GENERIC FUNCTIONS
# print(len(nums))
# print(min(nums))
# print(max(nums))
# print(sum(nums))

# new_nums = (1,2,2,2,5)
# new_nums.count(2)   # 3
# new_nums.index(5)   # 4
 
unsorted = (3, 5, 2, 4)
sorted_tuple = sorted(unsorted)
print(sorted_tuple)
