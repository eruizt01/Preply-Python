'''
ROAD MAP 
1. data types and variables- so we can record information/data in our program 
2. if conditions - how  to make data driven decision in our program 
3. lists- record data at scale
4. for loops- manipulate collections (lists, dictionaries, sets, tuples) at scale
5. while loops- repeating something until something happens
6. tuples- enforce standard
7. dictionary -mapping (creating connected data)

WHAT WE HAVE DISCUSSED SO FAR

what problems does dictionaries solve?
dictionary structure (key, value pairs)
usage of brackets in python 
printing dictionary 

modifying a key value pair
adding a key vaule pair 
getting a list of keys 
list of vaules
list of items (key value pairs)
'''


'''
STUDENT TEST PROBLEM


Create a program for a teacher to enter student marks

First ask how many students they want to process
Then prompt for name and score for that many students
add the name, score pair to a dictionary each time 

determine and print the average of marks
print the names of the students who scored more than average

'''

# Ask how many students


# student_quantity = int(input("Enter the number of students you want to grade"))
# student_marks = {}

# for students in student_quantity:
#     name = input("Enter student's name")
#     mark = input("Enter student's mark")
#     student_marks.{name : mark}


'''

'''
# scores = [45,32,67,89,32]
# names = ['Roy','Sharon','Threse','Niran','Ravi']

# # How to 
# #Roy got 45
# for i in range(len(scores)):
#    print(f"{names[i]} has got the following mark: {scores[i]}")


# student_score_info = {
#     'Roy':45,
#     'Sharon':32,
#     'Therese':67,
#     'Niran':89,
#     'Ravi':32
#     }

# print(student_score_info)

'''



student_score_info = {'Roy':45,
                      'Sharon':32,
                      'Therese':67,
                      'Niran':89,
                      'Ravi':32}

#ACCESSING DICTIONARY DATA
print(student_score_info['Roy'])

#MODIFY AN ELEMENT
student_score_info['Roy']=65

#ADDING A NEW KEY VALUE PAIR 
student_score_info['Shiromi']=99

#dictionaries are ordered. so the new value will append to the end. 
print(student_score_info)

#--------------

#DICTIONARY METHODS

#GETTING A LIST OF KEYS
print(student_score_info.keys())

#GETTING A LIST OF VALUES
print(student_score_info.values())

#GETTING A LIST OF KEY,VALUE PAIRS
print(student_score_info.items())

student_score_info = {'Roy':45,
                      'Sharon':32,
                      'Therese':67,
                      'Niran':89,
                      'Ravi':32}

# for student_name in student_score_info():
#     print(f"{student_name} got {student_score_info[student_name]}")

# for student, score in student_score_info.items(): #[('Roy', 65), ('Sharon', 32), ('Therese', 67),
#     print(f"{student} got {score}")

'''
# You have been given a item price dictionary.
# Recreate the dictionary with a 10% price hike 
'''

items = {
    'shoes':500,
    't-shirt':400,
    'hat':1000,
    'scarf':300
}

new_items ={}
# for name,price in items.items():
#     price += price * 0.10
#     new_items[name]=new_price


'''
# you have been given two lists. create a dictionary from them
'''

clothing_item_name = ['shoes','t-shirt','hat','scarf']
clothing_item_price = [500,400,1000,300]

'''
# incremennt an index variables starting from 0 to 3
# index both lists using the index variables and fill up the dictionary 
'''

#Create empty dict
clothing_items = {}
# for name in clothing_item_name: 

for i in range(len(clothing_item_name)):
    clothing_items[clothing_item_name[i]]=clothing_item_price[i]
# print(clothing_items)

'''
# collect the names and scores for 5 students
# create a dictionary with name as the key and score as the value 
# use the input function for above 

# calculate the average score 
# print the names of the student who scored above average
'''
# students = {}

# for i in range(5):
#     student_name = input("Enter student name: ")
#     student_score = input("Enter student mark: ")
#     students[student_name]=student_score 

# total_score = 0

# for score in students.values():
#     total_score += students[i]

# average_score = total_score / 5

# average = sum(students.values())/len(students.values())

# for student,score in students.items():
#     if students[score] > average:
#         print(student)

#CHECKING MEMBERSHIP
if "Roy" in student_score_info:
	print("Roy’s score is recorded")

#use the above to get the value of a key
#safely 
if 'Jordan' in student_score_info:
    print(student_score_info['Jordan'])
else:
    print("Jordan is not mentioned")


print(student_score_info.get("Jordan","Jordan is not mentioned"))

#REMOVING ENTRIES

#REMOVING A KEY VALUE PAIR AND RETURNING VALUE
#(POP REQUIRES THE KEY TO WORK)
value=student_score_info.pop('Ravi')
print(student_score_info)
print(value)

'''
# Exhaust the list by going over it. 
# if the scoore is lower than 45 print as fail. otherwise print as pass
# create a list of names of passed peoplee
'''

student_score_info = {'Roy':45,
                      'Sharon':32,
                      'Therese':67,
                      'Niran':89,
                      'Ravi':32}

# copy_of_student_score_info = copy(student_score_info)

passed = []
# for student in copy_of_student_score_info:
#     score = student_score_info.pop(student)
#     if score < 45:
#         print("Fail")
#     else:
#         passed.append(student)
#         print("Pass")

# student_names =  list(student_score_info.keys())
# i = 0 
# while len(student_score_info)>0:
#     student_name = student_names[i]
#     score = student_score_info.pop(student_name)
#     if score < 45:
#         print("Fail")
#     else:
#         passed.append(student_name[i])
#         print("Pass")
#     i +=1

#REMOVING A KEY VALUE PAIR AND RETURNING THE PAIR
#(POPITEM DOES NOT REQUIRE AN ARGUMENT TO WORK)
pair=student_score_info.popitem()
print(student_score_info)
print(pair)

#MERGING AND UPDATING 
extra_scores = {"Alice": 78, "Bob": 82}
student_score_info.update(extra_scores)    # bulk-add or overwrite
print(student_score_info)


#CLEARING AND COPYING
backup = student_score_info.copy()   # shallow copy of the dict
student_score_info.clear()            # remove all entries

'''

'''
Difference between shallow copy and deepcopy 

import copy

original = {
    "name": "John",
    "marks": [80, 90, 75]
}

# Shallow copy
shallow = original.copy()

# Modify the nested list
original["marks"][0] = 100

# Deep copy
deep = copy.deepcopy(original)


print("Original:", original)
print("Shallow:", shallow)
print("Deep:", deep)


'''

""" #CREATING DICTIONARIES FROM SEQUENCES
scores = [15,45,32,67,89,32]
names = ['Roy','Sharon','Threse','Niran','Ravi']

print(list(zip(names,scores)))
print(dict(zip(names,scores)))

# [('Roy', 15), ('Sharon', 45), ('Threse', 32), ('Niran', 67), ('Ravi', 89)]
# {'Roy': 15, 'Sharon': 45, 'Threse': 32, 'Niran': 67, 'Ravi': 89}

# dict_name.items()

fruits= {
    'Jack fruit':34,
    'Durian':90,
    'Wood apple':32
}

print(fruits.items())

for fruit, numbers in fruits: 
    print(fruit) """

#NESTED DICTIONARIES

information = {
    'Jonathan':{
        'first_name':'Jonathan',
        'last_name':'Harker'},
    'Agatha':{
        'first_name':'Agatha',
        'last_name':'Harker'},
    'Cleon':{
        'firt_name':'Cleon',
        'last_name':'Anderson'}
    }

print(information['Jonathan']['first_name'])
print(information['Agatha']['last_name'])

#create a  new entry for 'Jenny Henderson'

information['Jenny'] = {'first_name': 'Jenny', 
                        'last_name': 'Henderson'}