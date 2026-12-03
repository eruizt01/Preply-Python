import copy

""" '' 
1. Write a Python program where you define a list representing a grocery inventory.
Create a shallow copy of this inventory using the copy module. 
Write code to append a new item to the original inventory, 
and print both lists to demonstrate how the shallow copy behaves with a simple one-dimensional list.
''' """
#your answer goes here.

# grocery inventory
inventory = ["peanuts", "bread", "lettuce", "tomatoes", "juice", "granola"]

# shallow copy
backup = inventory.copy()

# add new item to the inventory
new_item = inventory.append("sandwiches")

# print both
print(inventory) # Original copy is modified as mutable element (list) behaves independently
print(backup) # remains with reference to original list, no sandwiches


''' 2. Write a program that asks a user for input to choose between a 'shallow' or 'deep' copy mode 
for a student gradebook list containing mutable sub-lists of scores.

Use an if-else condition to execute the corresponding copy method, 
modify a score in the copy, 
and print both lists to show the effect.
'''
#your answer goes here.

# Gradebook list with student names and sublist of scores
gradebook = ["Jenny",[88, 75, 66], "Kat",[31, 44, 64], "Charlie",[99, 88, 76], "Peter",[20, 55, 40]]

# Copy of the gradebook (which will be shallow or deep)
gradebook_copy = []

# Choose type of gradebook
type_of_gradebook_copy = input("Choose between a 'shallow' or 'deep' copy for student gradebook: ")

# Make deep or shallow copy according to user input
if type_of_gradebook_copy == 'shallow':
    gradebook_copy= gradebook.copy()
if type_of_gradebook_copy == 'deep':
    gradebook_copy = copy.deepcopy(gradebook) 

# Change one mark (Changing Jenny's second mark for purpose of testing)   
gradebook[1][1] = 99

print(f"Original gradebook: {gradebook}") # will show change, Jenny gets 99 on second grade on the list
print(f"Copy of gradebook: {gradebook_copy}")# only changes if user chooses shallow copy (list is mutable)


''' 3. Create a Python script representing a restaurant menu system using a list of mutable category lists. 
Use a for loop to iterate through the original menu and print items.
Then, create a shallow copy and a deep copy of the menu, 
use a for loop to modify an item in the shallow copy, 
and observe the results on the original.
'''

# your answer goes here.

menu = ["Starters",["Spring Rolls", "Focaccia", "Olives"], 
        "Lunch",["Pasta", "Tofu w/rice", "Rissotto"], 
        "Dessert",["Pie", "Cake", "Tiramisu"]]

# print only the dishes (items)
for i in range(1,len(menu),2):
    print(menu[i])

# copies

menu_shallow = menu.copy()
menu_deep = copy.deepcopy(menu)

# change an element
menu[1][0]= "Carpaccio"

print(f"Original: {menu} ") 
print(f"Deep copy: {menu_deep}") 
print(f"Shallow copy: {menu_shallow}") 


''' 4. Build a user profile manager using a dictionary 
where keys are usernames and values are lists of recent activity logs (mutable). 
Write code that prompts the user for a username, performs a shallow copy of their activity log list,
and appends a new login record using an if condition to check if the user exists.
'''
#your answer goes here.

# Build profile manager with user activities
user_profile = {
    "Jim": ["log in", "update profile", "upload photo"],
    "Connie": ["log in", "change password"],
    "Vim": ["create account"],
    "Phillip": ["log in", "add comment", "log out"],
    "Kat": [],
    }

# Prompt the user for a username 

user_query = input("Enter a username: ")

# If present, perform a shallow copy of their activity log list

if user_query in user_profile.keys():
    # shallow copy of list of activity
    copy_activity= copy.copy(user_profile.get(user_query))
    #add new log in
    user_profile[user_query].append("log in")
    #print shallow copy
    print(f"shallow copy: {copy_activity}") # Won't show the recent log in added to user profile
    print(f"original entry: {user_profile[user_query]}")
else:
    print("username does not exist")


''' 5. Define a tuple representing a weekly flight schedule, 
where each day contains a mutable list of passenger names. 
Write code to create a deep copy of this tuple's contents into a new structure, 
modify a passenger name in the copy's Tuesday list, 
and write an assertion or print statement proving that the original tuple's Tuesday list remains unchanged.
'''

#your answer goes here.

weekly_flight_schedule = (
    ("Monday", ["Anna", "Jim"]),
    ("Tuesday", ["Claudia", "Fonzo"]),
    ("Wednesday", ["Maya"]),
    ("Thursday", ["Sophia", "Gabriel"]),
    ("Friday", ["Eugenio", "Lucas"]),
    ("Saturday", ["Mateo"]),
    ("Sunday", []),
    )

# Deep copy

deep_copy_of_weekly_flight_schedule = copy.deepcopy(weekly_flight_schedule)

# Tuesday passengers: Reference to the second element of the second tuple
tuesday_passengers = deep_copy_of_weekly_flight_schedule[1][1]
# Change a passenger name
tuesday_passengers[1] = "Eugenio"

# Verify each copy

print(f"Original: {weekly_flight_schedule}\n") # Shows change
print(f"Deep Copy: {deep_copy_of_weekly_flight_schedule}")# Keeps original Tuesday passengers


''' 6. Implement a text-based inventory restocking tool 
using a while loop that runs until the user types 'exit'. 

The inventory is a dictionary mapping warehouse names to lists of item quantities.
Inside the loop, prompt the user to choose an item to restock, 
create a deep copy of the inventory dictionary before making updates to avoid corrupting audit logs, 
and print the state after each modification.
'''

#your answer goes here.

# inventory dict, maps warehouse locations to list of quantities (item names mapped in variable below)

warehouse_inventory = {
    "San Francisco": [24, 12, 36],
    "Oakland": [18, 0, 25],
    "San Jose": [30, 16, 42]
}

# map list to item names

items = ["TV", "Laptop", "Monitor"]

# Deep Copy for backup

backup = copy.deepcopy(warehouse_inventory)

# Empty item restock variable to use the while loop
item_restock = ""

# Enter loop to ask for restock, 'exit' to break
while True:
    item_restock = input("Choose item to restock, or write 'exit': ")
    # Break if 'exit'
    if item_restock == "exit":
        break
    # Check if item in warehouse
    if item_restock not in items:
            print("Error. Item not in any warehouse. Try again.")
            continue
    # Ask for location
    location = input("Choose location: ")
    # Check if location exists
    if location not in warehouse_inventory:
            print("Error. Missing warehouse location. Try again.")
            continue
    # Units to restock
    quantity_to_restock = int(input("Enter number of units to restock: "))

    # Handle correct input to update stock:
    if item_restock == "TV": 
            tv_current_stock = warehouse_inventory[location][0]
            warehouse_inventory[location][0]=quantity_to_restock + tv_current_stock
            #[[29], 12, 36]

    if item_restock == "Laptop":
            laptop_current_stock = warehouse_inventory[location][1]
            warehouse_inventory[location][1]= quantity_to_restock + tv_current_stock
    if item_restock == "Monitor":
            monitor_current_stock = warehouse_inventory[location][2]
            warehouse_inventory[location][2]=quantity_to_restock + monitor_current_stock
    

    print(f"Inventory: {warehouse_inventory}")
    print(f"Backup: {backup}")