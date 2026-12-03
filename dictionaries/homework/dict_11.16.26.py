# import copy

''' 1. A small bakery keeps a record of how many loaves it sold on each weekday. 
Store the data in a dictionary with keys "Mon", "Tue", "Wed", "Thu", "Fri" and these values: 40, 35, 52, 48, 60. 
Ask the user to type a day (for example "Wed") using input(). Check using the in keyword whether that day exists in the dictionary. 
If it does, print the number of loaves sold. If it does not, print "No record for that day". 
Do not use the get() method in this question.
'''

# your answer goes here.

""" 
sales = {
    "Mon" : 40,
    "Tue" : 35,
    "Wed" : 52,
    "Thu" : 48,
    "Fri" : 60,
    }

query = input("Type any day: ")

if query in sales.keys():
    print(sales[query])
else:
    print("No record for that day")
     """

''' 2. A pharmacy stores the price of medicines in a dictionary: 

{"Paracetamol": 120, "Cetirizine": 85, "Vitamin C": 250, "Antacid": 190}. 
Ask the user for a medicine name and a quantity (convert the quantity to an integer).
Use the get() method with a default message value of 0 to fetch the unit price. 
If the price is 0, print "Medicine not stocked". 
Otherwise print the total cost as a whole sentence that includes the medicine name, the quantity and the total.



# your answer goes here.

""" prices = {
    "Paracetamol": 120,
    "Cetirizine": 85, 
    "Vitamin C": 250, 
    "Antacid": 190
    }

medicine = input("Enter the medicine: ")
quantity = int(input("Enter a quantity"))

if medicine in prices:
    price = prices.get(medicine)
    if price ==  
    

"""  3. A school library tracks borrowed books in a dictionary where the key is the book title and the value is the borrower name:
{"Python Basics": "Nimal", "Robotics 101": "Kasun", "Data Science": "Sara", "Web Design": "Nimal", "AI Ethics": "Dilini"}.
Use a for loop to go through the dictionary and build a list of all book titles borrowed by "Nimal".
Then convert that list into a tuple and print the tuple along with the count of books using len().

 """

# your answer goes here.

""" borrowed = {
    "Python Basics": "Nimal", 
    "Robotics 101": "Kasun", 
    "Data Science": "Sara", 
    "Web Design": "Nimal", 
    "AI Ethics": "Dilini"
    } 

nimal_borrowed = [] 

for book, student in borrowed.items():
    if student == "Nimal":
        book = (book,)
        nimal_borrowed.append(book)
 
nimal_tuple = ()
 
for i in nimal_borrowed:
    nimal_tuple += i 

# Count books borrowed by Nimal
nimal_count = len(nimal_tuple)

print(f"Title of books borrowed by Nimal: {nimal_tuple}")
print(f"Number of books borrowed by Nimal: {nimal_count}")
 """

"""  4. A gym stores membership fees in a dictionary: {"Anna": 5000, "Brian": 0, "Chen": 5000, "Dev": 3500, "Elena": 0}. 
A member with a fee of 0 has left the gym. 
Create a copy of the dictionary using copy() so that you can safely remove entries while looping over the original. 
Loop over the copy, and for every member whose fee is 0, remove them from the original dictionary using pop() 
and print a line saying that the member has been removed along with the fee that was returned by pop(). 
After the loop, print the final dictionary and the total of all remaining fees.
 """
'''

# your answer goes here.
""" 
fees = {
    "Anna": 5000, 
    "Brian": 0, 
    "Chen": 5000,
    "Dev": 3500, 
    "Elena": 0
    }
# Generate fees copy to manipulate dict   
copy_of_fees = fees.copy()

# Remove out of stock items and print
for member, fee in copy_of_fees.items():
    if fee == 0:
        removed_member = fees.pop(member)
        print(f"The member {member} has been removed.\n Pop returned: {removed_member}")

# Add remaining fees
remaining_fees = sum(fees.values())

# Print
print(fees)
print(f"Total of remaining fees = {remaining_fees}")   
    
         """



""" 5. A call centre keeps a queue of customer tickets in a dictionary: 
{"T101": "Billing issue", "T102": "Login failure", "T103": "Refund request", "T104": "Slow app", "T105": "Password reset"}.
Use a while loop that keeps running as long as the dictionary is not empty. 
In each round, use popitem() to take the most recently added ticket, print which ticket is being handled, 
and count how many tickets contained the word "issue", "failure" or "request" in their description 
(use the in keyword on the text). 
Stop when the dictionary is empty and print the number of urgent tickets counted. 
Keep a separate list of the ticket IDs that were handled, in the order they were handled, and print it at the end.
"""
"""
# your answer goes here.

tickets = {
    "T101": "Billing issue", 
    "T102": "Login failure", 
    "T103": "Refund request", 
    "T104": "Slow app", 
    "T105": "Password reset"
    }

# count length to use in loop

urgent_tickets = 0
tickets_handled = []

# While tickets evaluates to True until there are no more elements in the tickets dict
while tickets:
    current = tickets.popitem()
    # If urgent, count
    if  "issue" in current[1]:
        urgent_tickets += 1
    if  "failure" in current[1]:
        urgent_tickets += 1
    if  "request" in current[1]:
        urgent_tickets += 1
    # Add only the ticket ID to the list of tickets handled
    tickets_handled.append(current[0])




# Print    
print(f"Tickets handled: {tickets_handled}")
print(f"Urgent tickets: {urgent_tickets}")


 6. An online electronics store has a main inventory dictionary: {"Laptop": 12, "Mouse": 50, "Keyboard": 30, "Monitor": 8}.
A supplier sends a delivery dictionary: {"Mouse": 20, "Monitor": 5, "Webcam": 15, "Headset": 10}.
First make a backup of the inventory using copy(). 
Then use update() carefully so that quantities of items that already exist are ADDED to the existing stock 
instead of overwriting it, and new items are added as new entries. 
You will need a for loop together with the in keyword and get() to achieve this, 
because update() alone would overwrite values. 
After merging, loop through the inventory and print a warning for every item with fewer than 15 units 
using the format "LOW STOCK: item (quantity)". 
Finally print both the backup and the updated inventory to prove that the backup was not changed.


# your answer goes here.

inventory = {
    "Laptop": 12,
    "Mouse": 50, 
    "Keyboard": 30, 
    "Monitor": 8
    }

delivery = {
    "Mouse": 20, 
    "Monitor": 5, 
    "Webcam": 15, 
    "Headset": 10
    }

inventory_copy = inventory.copy()

# Loop through the copy
# Note: Didn't use .get()
for item, stock in delivery.items():
    if item in inventory_copy.keys():
        # If present, add units delivered 
        updated_stock = {item : stock + inventory_copy[item]}
        inventory_copy.update(updated_stock)
    else:
        # Otherwise update the copy of the dictionary with new units
        new_item = {item : stock}
        inventory_copy.update(new_item)
    
    if stock < 15:
        print(f"LOW STOCK: Item {item} has only {stock} units remaining.")

print("Backup dictionary: ")    
print(inventory)

print("Updated dictionary: ")   
print(inventory_copy)

"""


 """7. A university department stores student records as a dictionary of dictionaries. 
Each student has a name as key and a nested dictionary as value, for example 
{"Amaya": {"marks": [78, 85, 90], "city": "Kandy"}, "Ruwan": {"marks": [40, 55, 38], "city": "Galle"}, "Selina": {"marks": [92, 88, 95], "city": "Colombo"}, "Tharindu": {"marks": [60, 42, 70], "city": "Jaffna"}}.
Write a program that does the following.
Make a deep copy of the records using copy.deepcopy() and a shallow copy using copy(). 

Then add a bonus of 5 marks to every mark of every student in the ORIGINAL dictionary 
using a for loop and nested for loop, 
and print the shallow copy and the deep copy to show which one was affected and explain in a short comment why. 

Next, ask the user for a student name using input(). 
Use the in keyword to check if the student exists. 
If they do, calculate the average of their marks and print "Pass" if the average is 50 or above, otherwise "Fail". If the student does not exist, print a message saying the student is not recorded. Finally, use a while loop with popitem() on the deep copy to remove students one at a time, and build a tuple of the names of all students whose average was below 50, printing the tuple at the end.



# your answer goes here.

student_records = {
    "Amaya": {
        "marks": [78, 85, 90], 
        "city": "Kandy"
        }, 
    "Ruwan": {
        "marks": [40, 55, 38],
        "city": "Galle"
        }, 
    "Selina": {
        "marks": [92, 88, 95], 
        "city": "Colombo"
        }, 
    "Tharindu": 
        {
            "marks": [60, 42, 70], 
            "city": "Jaffna"
        }
    }
# Deep copy
deep_copy_student_records = copy.deepcopy(student_records)

# Shallow copy
shallow_copy_student_records = student_records.copy()

# 5 point bonus for each mark to all students :)

for name in student_records.items():
    new_marks = []
    for marks, country in student_records.values():
        for i in range(3):
            actual_mark = marks[i]
            mark = actual_mark + 5
            new_marks.append(mark)
student_records[name].update({city, marks})

print(student_records)