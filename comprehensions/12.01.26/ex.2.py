
''' 2. A weather station recorded hourly temperatures in Celsius t
hroughout a warm afternoon. Given a list of float temperature readings, 
use a list comprehension with a filter condition to keep only the readings above 30.0 degrees and print the filtered list.

'''


temp_readings = [30.0, 12.2, 34.5, 20.4, 99.0, 29.5, 48.5]

# Filter readings above 30.0
temp_above_30 = [temp for temp in temp_readings if temp > 30.0]
print(temp_above_30)
