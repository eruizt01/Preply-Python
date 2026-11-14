'''
ROAD MAP 
1. data types and variables- so we can record information/data in our program 
2. if conditions - how  to make data driven decision in our program 
3. lists- record data at scale
4. for loops- manipulate collections (lists, dictionaries, sets, tuples) at scale
5. while loops- repeating something until something happens
6. tuples- enforce standard
7. dictionary -

WHAT WE HAVE DISCUSSED SO FAR

what problems does dictionaries solve?
dictionary structure (key, value pairs)
printing dictionary 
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
scores = [45,32,67,89,32]
names = ['Roy','Sharon','Threse','Niran','Ravi']

# # How to 
# #Roy got 45
# for i in range(len(scores)):
#    print(f"{names[i]} has got the following mark: {scores[i]}")


student_score_info = {
    'Roy':45,
    'Sharon':32,
    'Therese':67,
    'Niran':89,
    'Ravi':32
    }

print(student_score_info)

'''

BRACKET USAGE IN PYTHON 
[] - square brackets

    - list creation 
    - list indexing
    - list slicing
    - tuple indexing
    - tuple slicing
    - dictionary indexing 
    
()- round brackets 

    - tuple creation 
    - functions and methods
    - classes
    
{} - chain brackets (curly brackets)
    - F strings 
    - dictionary creation 
    - set creation
   
'''



# --------- MCQ TEST ON BRACKET USAGE IN PYTHON -----------------


'''
1. Which type of brackets is used to create a list in Python?
A. ()
B. {}
C. [] 
D. <>



2. Which brackets are used for list indexing and slicing?
A. ()
B. [] 
C. {}
D. <>



3. Which bracket type is used to access a value in a dictionary using a key?
A. ()
B. [] 
C. {}
D. <>



4. Which brackets are used to create a tuple?
A. []
B. {}
C. () 
D. <>



5. Which bracket type is used when calling a function or a method?
A. []
B. {}
C. () 
D. <>


6. Which brackets are used when defining a class in Python?
A. []
B. () 
C. {}
D. <>


7. Which bracket type is used to create a dictionary?
A. ()
B. []
C. {} 
D. <>


8. Which brackets are required when using an f-string?
A. ()
B. []
C. {} 
D. <>


9. In the statement `fruits['cherries'] = 12000`, which brackets are used around the key?
A. ()
B. [] 
C. {}
D. <>


10. Which of the following correctly matches the bracket type with its usage?
A. () - dictionary creation 
B. [] - function calls 
C. {} - list slicing 
D. () - tuple creation 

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
You have been given a item price dictionary.
Recreate the dictionary with a 10% price hike 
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
you have been given two lists. create a dictionary from them
'''

clothing_item_name = ['shoes','t-shirt','hat','scarf']
clothing_item_price = [500,400,1000,300]

'''
incremennt an index variables starting from 0 to 3
index both lists using the index variables and fill up the dictionary 
'''

#Create empty dict
clothing_items = {}
# for name in clothing_item_name: 

for i in range(len(clothing_item_name)):
    clothing_items[clothing_item_name[i]]=clothing_item_price[i]
print(clothing_items)

'''
collect the names and scores for 5 students
create a dictionary with name as the key and score as the value 
use the input function for above 

calculate the average score 
print the names of the student who scored above average
'''
students = {}

for i in range(5):
    student_name = input("Enter student name: ")
    student_score = input("Enter student mark: ")
    students[student_name]=student_score 

# total_score = 0

# for score in students.values():
#     total_score += students[i]

# average_score = total_score / 5

average = sum(students.values())/len(students.values())

for student,score in students.items():
    if students[score] > average:
        print(student)