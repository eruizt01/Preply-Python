'''
Create 5 variables (int, str, float, bool and None) about your favourite movie/sport etc. 
use 3 of the variables to print a dynamic sentence
'''

# players = 11
# team_name = 'Barcelona'
# avg_wins = 10.5
# season_winner = False
# relegations = None 

# print(f"My team is {team_name} it has {players} players, it has won in average {avg_wins}.")

'''
Get the users age. 
Print "you can vote now" if the user is 18 or older
otherwise print 'you cannot vote yet'

if the user is an adult, further classify the as below 

18 (inclusive) to 25 - young adult 
25 (inclusive) to 45 - middle aged 
45 (inclusive) and beyond - senior citizen

print the categorizationa the end


18---------25-------45------
    young
    adult



'''

# user_age = input("Enter your age: ")

# if int(user_age) < 18:
#     print("you cannot vote yet")
# else:
#     print("you can vote now")
#     if user_age < 25:
#         print("you are a young adult")
#     elif user_age >=25 and user_age < 45:
#         print("you are a middle aged")
#     else:
#         print("you are a senior citizen")  
    
'''
You are creating a student score management system 
Ask the user, how many students they will manage
Get the score of that many students, one at a time and add it to a list

Calculate the average score and print it.
'''

# student_number = int(input("How many students do you manage? "))

# student_list = []
# total_score = 0

# for i in range(student_number): 
#     student_id = 
#     score = int(input("Please enter the score: "))
#     total_score += score
#     student_list.append(score)

# average = total_score / student_number   
# print(f"The average score is {average}")
    

'''
You want to go to the supermarket. Simulate the actions done there
using a list. adding an item to the basket will be like adding an 
item to the basket list and etc. 

1. create empty basket
2. add cheese to it 
3. add bread and eggs to it 
4. replace the cheese with cottage cheese
5. add grapes between cottage cheese and bread
6. remove eggs

7. remove cottage cheese
8. print the contents of the basket
'''  

# supermarket_list = []
# supermarket_list.append("cheese")
# supermarket_list.extend(["bread","eggs"])
# supermarket_list[0] = "cottage cheese"

# supermarket_list.insert(1,"grapes")
# supermarket_list.remove("eggs")

'''
Print from 1 to 10 using a while loop 
'''
# x = 1
""" while x < 11:
    print(x)
    x+=1
 """
# while True:
#     print(x)
#     if x == 1:
#         break
#         x+=1

'''
GEt the age from the user
A valid age should be between 0 and 100 
The program should only end if 
    1. a valid age is given 
    2. user enters 'exit' instead of age 

otherwise show an error message and ask for the age again
'''
while True:
    user_input = input("Enter a valid age (1-100) or type 'exit'")
    if user_input == "exit":
        break
    elif int(user_input)<101:
        break
    else:
        print("wrong input. Please try again.")


'''
Get the user vehicle registration number: 
    - CAD-3489
    - Three english letters 
    - A dash in the middle 
    - 4 digits followed by the dash 

'''

# name = 'dean'
# if 'd' in name: 
#     print("name has d in it")


# split method in python

while True:
    user_vehicle_reg = input("enter a valid registration number: ")
    # Check if we have a dash
    if "-" not in user_vehicle_reg or user_vehicle_reg[3]!='-':
        print("add a dash after the first three english characters ('-')")
        continue

    reg_num_components = user_vehicle_reg.split('-')
    # check two separate components of the reg. number
    # alphabetic section should be 3 characters long and contain only english letters
    # numeric section should be 4 characters long and contain only numbers
    
    if len(user_vehicle_reg[0]) != 3:
        print ("error. reg. number should have 3 english letters")
        continue
    if not user_vehicle_reg[0].isalpha():
        print("The first three characters must be english letters.")
        continue
    if len(user_vehicle_reg[1]) != 4:
        print ("error. reg. number should have 4 numbers")
        continue
    if not user_vehicle_reg[1].isnumeric():
        print("The last four characters must be numbers.")
        continue
    
    break

    
# ['CAD','3802

