""" Exercise 1: Warm-up (basic iteration)
python
inventory = {"apples": 12, "bananas": 5, "cherries": 30, "dates": 0}
Print every fruit name using .keys().
Compute total units using .values().
Print each pair as apples: 12 using .items().
Count how many items are out of stock.

Expected: total = 47, out of stock = 1 

#Dictionary
inventory = {"apples": 12, "bananas": 5, "cherries": 30, "dates": 0}

# Print fruits
print(inventory.keys)

# Define variables for number of fruits and out of stock
number_of_fruits = 0
out_of_stock = 0

# Loop to find number of fruits and out of stock
for i in inventory.values():
    number_of_fruits += i
    # If out of stocks, add one to the total value
    if i == 0:
        out_of_stock =+ 1

print(f"Total fruits : {number_of_fruits}, Out of stock items: {out_of_stock}")

"""
# Exercise 2

scores = {"Ana": 91, "Ben": 74, "Carla": 88, "Diego": 62, "Elena": 88}

      
# 1. Build a list of names with a score of 80 or more (one comprehension over .items()).


# List of students scoring over 80
scores_over_80 = []

for student, score in scores.items():
    if score >= 80:
        scores_over_80.append(student)
        
print(f"Scores over 80: {scores_over_80}")

#2. Find the top scorer as a (name, score) tuple using max() on .items() with a key= function.

max_scorer_name = max(scores, key=(scores.get))
max_score = scores[max_scorer_name]
                   
print(f"The maximum score was {max_score}, awarded to the student {max_scorer_name}")

#3. Compute the class average.

class_average = (sum(scores.values()) / len(scores))
print(f"Average of the class was {class_average}")
    

#4. Return every student tied at the second-highest distinct score.

# Copy of the scores dict and remove the highest (we know is Ana)
new_scores_without_max = scores 
del new_scores_without_max['Ana']


second_highest_score = 0

print(f"Second highest scores were: ")

# go through the dictionary without the max score until a score is smaller than the second highest:

while len(new_scores_without_max) > 0:
    max_scorer_name = max(new_scores_without_max, key=(new_scores_without_max.get))
    if new_scores_without_max[max_scorer_name] < second_highest_score:
        break
    else:
        second_highest_score = new_scores_without_max[max_scorer_name]
        print(max_scorer_name)
        del new_scores_without_max[max_scorer_name] 

print(f"tied with a score of {second_highest_score} .")

# Exercise 3: Inverting dictionaries

capitals = {"Chile": "Santiago", "France": "Paris", "Japan": "Tokyo"}
grades = {"Ana": "A", "Ben": "B", "Carla": "A", "Diego": "C", "Elena": "B"}

# 1. Invert capitals into {capital: country} with a dict comprehension.

inverted_capitals = {v: k for k, v in capitals.items()}
print(inverted_capitals)


# 2. Invert grades. Values repeat, so the result must group names into lists. 
# Do it twice: once with a plain if/else, once with .setdefault().

# With if/else
inverted_grades = {}
grades_list = []
for name, grade in grades.items():
    grades_list[grade].append(name)
    inverted_grades[grade]=grades_list
    
print(inverted_grades)

inverted_grades = {}

for name, grade in grades.items():
    inverted_grades.setdefault(grade,[]).append(name)
print(inverted_grades)


