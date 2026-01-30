    # ......University portal......
state = input("Enter your state").lower()
if state =="karachi":
    print("you are eligiable  in our University for further study") 
else:
    print("you are not eligiable in our University")    
age = int(input("Enter your age "))
if age >= 20 :
    print("you are eligible for further study ")
else:
    print("You are not eligible. Next time, try!")
    exit() 
percantage = int(input("Enter your percantage"))  
if percantage  >= 80 :
    print ("you are eligible for medical depart"),
elif percantage >= 75:
    print("you are eligible for computer depat"),
elif percantage >= 70 :
    print("you are eligible for commerce"),
else:
    print("you are not eligible for this program" )
    exit()

# program availiable


medical = ["MBBS", "BDS", "DPT", "Nursing", "Pharmacy"] 
computer = ["Computer Science", "Software Engineering", "AI", "Data Science"]
commerce = ["B.Com", "BBA", "CA", "ACCA"]
print("Select your field:")
print("1. Medical")
print("2. Computer")
print("3. Commerce") 
choice = int(input("Enter your choice (1/2/3): "))
if choice == 1:
    field = "Medical"
    courses = medical 
elif choice == 2:
    field = "Computer"
    courses = computer
elif choice == 3: 
   field = "Commerce"
   courses = commerce
else: 
  print("Invalid choice!")
  exit()

print(f"\n{field} Courses:")
for i, course in enumerate(courses, start=1):
    print(i, course)

course_choice = int(input("Select a course number: "))
selected_course = courses[course_choice - 1]

print("\nYou selected:")
print("Field:", field)
print("Course:", selected_course)

programs = {


     "Medical": {
         "duration": "4 years",
         "semester_fee": 150000,
         "admission_fee": 50000
     },
     "Computer": { 
         "duration": "4 years",
         "semester_fee": 120000,
         "admission_fee": 50000
     },
     "Commerce": {

 
         "duration": "4 years",
         "semester_fee": 100000,
         "admission_fee": 50000
     }
 }


print(f"Duration: {programs[field]['duration']}")
print(f"Semester Fee: {programs[field]['semester_fee']}")
print(f"Admission Fee: {programs[field]['admission_fee']}")