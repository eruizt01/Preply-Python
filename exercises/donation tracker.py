'''
Python Problem: Community Book Donation Tracker

A community center is collecting donated books.
Each book donation is recorded as a tuple: (book_title, category, quantity)
The categories are:
"Education"
"Science"
"Fiction"
"History"

Requirements

Create an empty list called donations.

Ask the user how many donations they want to enter.

Use a while loop to collect donation details.

Ask for the book title.
Ask for the category.
Ask for the quantity.
Store the information as a tuple.
Add the tuple to the list.

Use an if condition to check whether the category is one of the valid categories.

If not valid, display an error message and do not add the donation.

After all donations are entered, use a for loop to display all donations.

Use tuple unpacking when reading each tuple from the list.

Calculate the total number of books donated.

Find and display the category with the highest number of donated books.

Count how many donations belong to the "Education" category.

If the total number of books donated is:

100 or more, display "Donation Goal Achieved"
Otherwise, display how many more books are needed to reach 100.

Display a summary showing:

Total donations recorded
Total books donated
Number of Education donations
Category with highest donations
'''

# create empty donations list
donations = []

# categories will be a tuple

categories = ("Education", "Science", "Fiction", "History")
num_of_donations = input("Enter the number of unique books you plan to donate: ")
donation_counter = 0

while int(num_of_donations) > donation_counter:
    title = input("Please enter the book's title: ")
    category = input("Please enter the book's category: ")
    if category not in categories:
            print ("Invalid category. Category must be one of the following: Education, Science, Fiction or History.")
            continue
    quantity = input("Please enter the book quantity: ")
    if not quantity.isnumeric(): 
            print ("please enter a valid number")
            continue
    quantity = int(quantity)        
    # Assuming each book data has been entered correctly
    new_book = (title, category,quantity)
    donations.append(new_book)
    
    #Add to donation counter
    donation_counter = donation_counter + 1
    
print(f"Here is a list of the donations: {donations} .")


# Calculate the total quantity of books that have been donated

quantity_books_donated = 0

# generate a variable for each category

education_books_donated = 0
science_books_donated = 0
fiction_books_donated = 0
history_books_donated = 0

# maintain a  highest cateogry variable and update it in every iteration in the for loop

highest_num_books = 0
highest_category = ""

# donation processing
for donation in donations:
    # Add to total donated books using quantity
    category = donation[1]
    num_books = donation[2]

    if num_books>highest_num_books:
        highest_category=category

    quantity_books_donated = quantity_books_donated + donation[2]
    
    if category == "Education":
        education_books_donated = education_books_donated + num_books
    elif category == "Science":
        science_books_donated = science_books_donated + num_books
    elif category == "Fiction":
        fiction_books_donated = fiction_books_donated + num_books
    elif category == "History":
        history_books_donated = history_books_donated + num_books
        
#Dictionary of variables paired with its total books

total_per_category = {"Education" : education_books_donated, "Science" : science_books_donated, "Fiction" : fiction_books_donated, "History" : history_books_donated}

# highest_category = max(total_per_category(value) 
highest_category = max(total_per_category, key=total_per_category.get)
print(f"Highest category of books donated: {highest_category}")

print(f"Total books donated is {quantity_books_donated}")

#Print total books on education

print(f"Total books on Education is {education_books_donated}")

