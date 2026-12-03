''' 5. An airline baggage desk stores passenger ticket numbers and luggage weights as a list of tuples,
where each tuple holds a ticket string and a float weight in kilograms. 
Use a dictionary comprehension to create a dictionary mapping each ticket number to "Overweight"
if the bag exceeds 23.0 kg, or "Cleared" if it does not.

'''

ticket_and_luggage_weights = [("32423", 22.5),("12423", 23.0),("31111", 12.2),("55523", 24.1),("42555", 0.0),("11211", 22.9),("51221", 25.0) ]

#label "Cleared" or "Overweight"
cleared_lugagge = {ticket[0]:"Overweight" if ticket[1] > 23.0 else "Cleared" for ticket in ticket_and_luggage_weights}

print(cleared_lugagge)