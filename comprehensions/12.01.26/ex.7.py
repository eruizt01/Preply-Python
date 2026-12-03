''' 7. A university department collects course codes and student enrollment numbers in a dictionary, 
and uses a while loop to let an administrator enter new course entries until they type "done". 
Once data entry finishes, use a dictionary comprehension to create a final schedule dictionary 
that keeps only courses with at least 10 students and labels their room size as "Large Hall" if enrollment is 40 or more, 
or "Standard Room" otherwise.

'''
#Keys = course codes and Values= number of students per course
course_enrollment = {
    "CS101": 45,
    "CS102": 38,
    "CS201": 32,
    "CS202": 27,
    "CS301": 19,
    "CS302": 24,
}

while True:
    new_course_code= input("Enter new course code or type 'done' to exit the program: ")
    # handle exit program 
    if new_course_code == 'done':
        break
    # handle adding of existing course
    if new_course_code in course_enrollment.keys():
        print("Course already exists in our database. Try again.")
        continue
    # ask user for number of students to enroll in new course
    new_course_students = int(input(f"Enter student enrollment number for {new_course_code}: "))
    # Add new course to dict
    course_enrollment[new_course_code]=new_course_students
    print("Course succesfully added.")

# new dict with course classified by classroom size
hall_size = {course:"Large Hall" if students >= 40 else "Standard Room" for course, students in course_enrollment.items()}  
print(hall_size)  
    
