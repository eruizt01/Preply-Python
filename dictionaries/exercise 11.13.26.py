""" 1. Library Book Borrowing System

Create a program for a librarian to record books borrowed by students.

Ask the librarian how many books need to be recorded.

For each book, ask for the book title and the number of days it has been borrowed.

Store the book titles in a list and the borrowing durations in another list.

After collecting the information, display all books and their borrowing durations.

If a book has been borrowed for more than 14 days, display a message saying that the book is overdue.

"""

# Ask how many books need to be recorded
num_of_books = int(input('Enter number of books to record: '))

# A list for title and duration 
book_title = []
borrowed_days = []

# For every recorded book, enter title and days borrowed and add to corresponding list
for i in range(num_of_books):
    title = input(f'Enter book {i + 1} title: ')
    book_title.append(title)
    days_borrowed = int(input('Enter number of days it has been borrowed: '))
    borrowed_days.append(days_borrowed)

# Display books and corresponding duration
for i in range(num_of_books):
    title = book_title[i]
    days = borrowed_days[i]
    
    print()
    print(f"Book title: {title}.\nBorrowing duration: {days} days.")
    if days > 14:
        print("This book is overdue.")
    print()



"""


2. Grocery Store Sales Tracker

Create a program for a grocery store cashier to record daily sales.

Ask how many products were sold.

For each product, ask for its name and selling price.

Store product names and prices in separate lists.

Calculate and display the total sales amount.

Display the names of all products that were sold for more than 1000.

If the total sales amount exceeds 10000, display a message indicating that the store had a good sales day.

3. Restaurant Order Management System

Create a program for a restaurant employee to record customer orders.

Ask how many customers placed orders.

For each customer, ask for their name and the number of meals they ordered.

Store each customer's name and meal quantity in a dictionary.

After collecting all orders, display the total number of meals ordered.

Display the names of customers who ordered more than 3 meals.

If a customer orders more than 5 meals, display a message indicating that the order requires special preparation.

4. Electricity Consumption Monitor

Create a program for an electricity company to record the monthly electricity consumption of households.

Ask how many households need to be processed.

For each household, ask for the household owner's name and electricity consumption in units.

Store each household owner's name and consumption in a dictionary.

Calculate the average electricity consumption.

Display the names of households that consumed more than the average.

If a household consumes more than 300 units, classify it as a high-consumption household.

5. Cinema Ticket Booking System

Create a program for a cinema to manage ticket bookings.

The cinema has three ticket categories:

Standard: 1000
Premium: 2000
VIP: 3500

Ask how many customers want to book tickets.

For each customer, ask for their name, ticket category, and number of tickets required.

Store each booking as a tuple containing the customer's name, ticket category, and ticket quantity.

Store all bookings in a list.

Use a loop to process all bookings and calculate the total revenue.

If a customer books more than 5 tickets, apply a 10 percent discount to their booking.

If the customer enters an invalid ticket category, ask them to enter the category again using a while loop.

Finally, display all bookings and the total revenue.

6. Hotel Room Management System

Create a program for a hotel receptionist to manage room reservations.

The hotel has the following room types and their nightly rates:

Single: 5000
Double: 8000
Suite: 15000

Use a dictionary to store the room types and their rates.

Ask how many customers need reservations.

For each customer, ask for their name, room type, and number of nights they want to stay.

Validate the room type using a while loop. If the customer enters an invalid room type, ask again.

Store each reservation as a tuple containing the customer's name, room type, and number of nights.

Store all reservations in a list.

Calculate the total bill for each customer.

If a customer stays for more than 5 nights, apply a 15 percent discount.

Display all customer reservations and their final bills.

Finally, calculate and display the total revenue expected by the hotel.

7. Delivery Service Management System

Create a program for a delivery company to manage its daily deliveries.

The company wants to record information about all deliveries assigned to its delivery drivers.

Ask how many deliveries need to be registered.

For each delivery, ask for:

Customer name
Delivery distance in kilometres
Package weight in kilograms
Delivery priority (Normal, Express, or Urgent)
Store each delivery as a tuple containing the customer's name, distance, weight, and priority.

Store all deliveries in a list.

Use a dictionary to define the delivery charges:

Normal: 200
Express: 500
Urgent: 1000

Calculate the delivery charge using the following rules:

Every delivery has a base charge based on its priority.
Add 50 for every kilometre travelled.
If the package weighs more than 10 kg, add an additional 500.
If the delivery distance exceeds 50 km, add an additional 20 percent to the calculated charge.
Use a while loop to ensure that the delivery priority is valid. If an invalid priority is entered, ask again.

After registering all deliveries:

Display the details of every delivery.
Calculate and display the total revenue.
Display the number of Normal, Express, and Urgent deliveries.
Identify the delivery with the highest delivery charge.
Calculate the average delivery charge.
Display the names of customers whose delivery charges are higher than the average.
 """