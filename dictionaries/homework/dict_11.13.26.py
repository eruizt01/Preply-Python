''' 1. A small bakery keeps its daily prices in a dictionary 
where each key is a pastry name (string) and each value is its price (integer). 
Create a dictionary with at least five pastries and their prices. 
Print the price of one pastry by accessing it using its key. 
Then change the price of one pastry, add a brand new pastry with its price, and print the whole dictionary.

'''

""" 
# Pastries dictionary
pastries = {'Brownie': 5,'Scone': 8,'Cookie': 3,'Cinamon Roll': 7,'Blondie': 5 }

#Print the price of one pastry by accessing it using its key. 

print(f"The price of the Scone is {pastries["Scone"]}")    

#Change the price of one pastry

pastries["Brownie"]=6

#Add one pastry with price 

pastries["Croissant"]= 7

#Print the whole dictionary
# print(pastries)
 """


''' 2. A library stores the number of copies available for each book in a dictionary 
(book title as key, copies as value). 
Create a dictionary with at least five books. 
Using a for loop with the items() method, print a line for every book in the format:
"Title has N copies available". 
Also use an if condition inside the loop to print an extra message "Low stock" 
whenever a book has fewer than 3 copies.

'''

""" # Book dictionary with 5 books
books = {
     'Crime and Punishment' : 2,
     'Moby Dick':10, 
     'Wimpy Kid':12, 
     'The Oddyssey':2,
     'Wuthering Heights':8
     }

# Print copies per book in predefined format
 for book, copies in books.items():
     print(f"{book} has {copies} copies available")
     # Print low stock if < 3
     if copies < 3:
         print("Low Stock")
     
"""
     


''' 3. A gym keeps member names in one list and the number of days each member visited this month in another list. 
Create two lists with at least six members each. 
Using a for loop with range(len(...)) and an index variable, build a dictionary 
where the member name is the key and the number of visits is the value. 
Then loop through the dictionary using keys(), values() or items() to find and print the total number of visits across all members 
and the name of every member who visited more than 15 days.

'''
""" 
# Create lists
list_of_members = ['James', 'Kim', 'Anna', 'Fonzo', 'Clausi', 'Bunny']
monthly_visits = [9, 16, 4, 0, 20, 8]

# Empty dictionary to populate with members:visits
 members = {}

#Populate dictionary from both lists with a for loop
for i in range (len(monthly_visits)):
    members[list_of_members[i]]=monthly_visits[i]
   
# Find and print the total number of visits across all members

total_visits = sum(members.values())
print(f"Total visits across all members: {total_visits}")

#Print every member that came to the gym over 15 days
print("Members that came more than 15 days: ")

# name of every member who visited more than 15 days
for name, days in members.items():
    if days > 15:
    print(name) """

''' 4. A school canteen has the current stock of items in a dictionary (item name as key, price in rupees as value). 
The canteen is introducing a 15 percent discount on all items 
and a flat 5 rupee packaging fee on any item whose discounted price is still above 200.
Create a dictionary with at least six items, 
then build a brand new dictionary containing the final prices after applying the discount and the fee rule. 
Do not modify the original dictionary. 
Print both dictionaries at the end.

'''
""" 
 stock = {
     'fries':300,
     'nuggets':200,
     'wraps':500, 
     'sandwich':1000,
     'juice':400, 
     'milk':230
     }

# Copy the stock dictionary to introduce 15% discount on all items
 updated_stock = stock.copy()

# For loop to adjust price to the dict
# Round to give exact amount of rupees

 for item,price in updated_stock.items():
     new_price = round(price * 0.85)
     #Consider packaging fee if item is
     if new_price > 200:
         new_price += 5  
     #Update price
     updated_stock[item]=new_price

# Print both dictionaries
 print()
 print("First stock dictionary: ")
 print(stock)
 print()
 print("Updated dictionary ")
 print(updated_stock)

 """
''' 5. A pharmacy wants a small tool to record sales for the day. 

Use a while loop to repeatedly ask the user for a medicine name and the quantity sold. 
If a medicine name is entered again, add the new quantity to the existing quantity in the dictionary 
instead of overwriting it.
The user types "done" as the medicine name to stop. 
Remember that input() returns a string, so convert the quantity to the correct data type. 
After the loop ends, print every medicine with its total quantity sold, and print the name of the medicine that sold the most.
'''
""" # Dictionary to store
daily_sales = {}

#Instructions to the user
print('Enter medicine name and quantity sold, type done to exit')

#Enter while loop to populate daily sales
while True:
    name = input('Medicine name: ')
    if name == 'done':
        break        
    quantity = int(input("Quantity sold: "))
    # check if the medicine is in the dict
    # if so, add the units already stored in the dictionary to the quantity
    if name in daily_sales.keys():
        quantity = daily_sales[name] + quantity
        daily_sales[name]=quantity
    # if new medicine, just add it to the dictionary
    else:
        daily_sales[name]=quantity
    
# compute total quantity sold
total_sales = sum(daily_sales.values())

# Medicine that sold the most
#This is the fastest solution using .max and .get method

best_seller = max(daily_sales, key=(daily_sales.get))


# Other alternative is to compute the best selling quantity fist
# Using .max() in the values()
# Once retrieved the best selling Q, iterate through the dictionary looking for the item who sold that quantity

best_selling_quantity = max(daily_sales.values())
for name, quantity in daily_sales.items():
    if quantity == best_selling_quantity:
        best_seller = name
    #Note: This solution assumes only one best seller
    # Otherwise we should create an if condition and store the best sellers inside a list

print(f"Total sales: {total_sales}")
print(f"Best seller: {best_seller}")
 """
    

''' 6. A cricket coach records the runs scored by each batsman across five matches. 

Ask the user (using input and a for loop) to enter the name of 4 batsmen, 
and for each batsman use a nested for loop to collect the runs from 5 matches into a list. 

Store each batsman's name as the key and the list of runs as the value in a dictionary. 

Then loop through the dictionary to calculate each batsman's average runs, store the averages in a second dictionary,
and print the name of the batsman with the highest average. 

Finally, print the names of all batsmen whose average is below the overall average of all batsmen.

'''
""" # Store runs in a new dict
runs_scored = {}

# Ask user to enter names of 4 batsmen and runs from 5 matches

for i in range(4):
    name = input("Enter batsman name: ")
    runs = []
    # Nested loop to record runs per game
    for i in range(5):
        runs_per_game = int(input(f"Enter runs for match {i + 1}: "))
        runs.append(runs_per_game)        
    runs_scored[name]=runs
    

# Store average runs per player
average_runs = {}
highest_average = 0
players_highest_average = ""


# Loop to calculate average:
for name, scores in runs_scored.items():  
        average = sum(scores)/3
        # store highest average
        if average > highest_average:
            highest_average = average
        # add to average_runs dict
        average_runs[name]= round(average)
        # Calculate highest average achiever
        if average >= highest_average:
            players_highest_average = name

    
 # Print

print(f"Total set of players and scores: {runs_scored} \n")
print(f"Average scores by player: {average_runs}")
print(f"Highest average is: {players_highest_average}")
   
    
 """

''' 7. A delivery company tracks parcels. 

Each parcel has an ID (string), and the data about it is stored as a tuple in the form 
(destination city, weight in kg, delivery status), where status is either "delivered" or "pending". 

Create a dictionary with at least six parcels where the key is the parcel ID  and the value is the tuple. 
Write code that: 
    (a) uses tuple indexing to count how many parcels are still pending, 
    (b) calculates the total weight of all pending parcels, 
    (c) builds a second dictionary that groups parcel IDs by destination city, 
        where each key is a city and each value is a list of parcel IDs going there, and 
    (d) uses a while loop to repeatedly ask the user for a city name, 
        printing the list of parcel IDs for that city or the message "No parcels found" if the city is not in the dictionary, 
        until the user types "exit".


'''
parcels = {
    '2332' : ('Paris', 44, 'pending'),
    '1845': ('London', 12, 'delivered'),
    '3901': ('Berlin', 28, 'pending'),
    '4726': ('San Francisco', 35, 'delivered'),
    '5183': ('Paris', 19, 'pending'),
    '6240': ('Santiago', 52, 'delivered')
}

# Count pending parcels
pending_total = 0

# Weight of pending parcels
pending_weight = 0




""" 
# Solution 1: If the word pending is in data add 1
for ID, data in parcels.items():
    if 'pending' in data:
        pending_parcels += 1 """
        
# Solution 2: with tuple indexing
for parcel in parcels.values():
    if parcel[2] == 'pending':
        pending_total += 1 
        pending_weight += parcel[1]
           

print(f"Total pending parcels are: {pending_total}")

print(f"Aggregated weight of pending parcels is: {pending_weight}")

# Calculate the total weight of all pending parcels 

#Group parcel IDs by destination city
destination = {}

for ID, data in parcels.items():
    destination[data[0]]=ID

print(destination)

# Repeatedly ask the user for a city name, 
# printing the list of parcel IDs for that city 
# or the message "No parcels found" if the city is not in the dictionary, 
# until the user types "exit".

while True:
    city = input('Please enter city name, or type exit: ')
    parcel_IDs = []
    if city == 'exit':
        break
    for ID, data in parcels.items():
        if city == data[0]:
            parcel_IDs.append(ID)
    if len(parcel_IDs)== 0:
        print("No parcels found") 
    else:
        print(parcel_IDs)
           
    