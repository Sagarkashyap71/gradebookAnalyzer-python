# --------------------------------
#     Name - Sagar Kashyap
#     Date - 25th November 2025
#     Title - Gradebook Analyzer
# --------------------------------

import csv
import statistics

print("This tool helps you to generate students marks and analyze their performance")
print("-----> Welcome to Gradebook Analyzer <-----")   
print("Choose one of the following ways to get data for gradebook analyzer ->")
print("1. Enter Data Manually")
print("2. Load Data From CSV")
print("3. Exit")

choice = int(input("Please Enter Your Selected choice: "))

# ----------------------------------------------------
# OPTION 1 → MANUAL ENTRY
# ----------------------------------------------------
if choice == 1:
    data = {}
    students = int(input("Enter your class strength: "))
    
    for i in range(students):
        name = input(f"Enter Name of student {i+1}: ")
        mark = float(input("Enter Marks of student: "))
        data[name] = mark

# ----------------------------------------------------
# OPTION 2 → CSV LOAD
# ----------------------------------------------------
elif choice == 2:
    data = {}
    file = input("Enter your CSV file name (with .csv): ")
    
    try:
        with open(file, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if row == []:
                    continue
                name, marks = row
                data[name] = float(marks)
        
        print("Your File Loaded Successfully")
        print(data)

    except FileNotFoundError:
        print("File not found!")
        exit()

# ----------------------------------------------------
# OPTION 3 → EXIT
# ----------------------------------------------------
elif choice == 3:
    print("Exiting...")
    exit()

else:
    print("Invalid Choice!")
    exit()


# ----------------------------------------------------
# FUNCTIONS → Average, Median, Max, Min
# ----------------------------------------------------
def avg():
    return sum(data.values()) / len(data)

def median():
    return statistics.median(data.values())

def maxim():
    max_name = max(data, key=data.get)
    return max_name, data[max_name]

def minim():
    min_name = min(data, key=data.get)
    return min_name, data[min_name]


# ----------------------------------------------------
# GRADE ASSIGNMENT
# ----------------------------------------------------
grade_data = {}

for name, score in data.items():
    if score >= 90:
        grade = 'A'
    elif score >= 80:
        grade = 'B'
    elif score >= 70:
        grade = 'C'
    elif score >= 60:
        grade = 'D'
    else:
        grade = 'F'

    grade_data[name] = grade

print("\nGrades Assigned:")
print(grade_data)


# ----------------------------------------------------
# PASS & FAIL LIST (List Comprehension)
# ----------------------------------------------------
passed = [name for name, s in data.items() if s >= 40]
failed = [name for name, s in data.items() if s < 40]

print("\nPassed Students:", passed)
print("Failed Students:", failed)


# ----------------------------------------------------
# PRINT FORMATTED TABLE
# ----------------------------------------------------
print("\n-------------------------------------------")
print("Name\t\tMarks\tGrade")
print("-------------------------------------------")

for name in data:
    print(f"{name:<15}\t{data[name]:<5}\t{grade_data[name]}")

print("-------------------------------------------")


# ----------------------------------------------------
# SHOW STATISTICS
# ----------------------------------------------------
print("\n============== STATISTICS ==============")
print(f"Average Marks : {avg():.2f}")
print(f"Median Marks  : {median()}")

top_name, top_score = maxim()
low_name, low_score = minim()

print(f"Topper        : {top_name} ({top_score})")
print(f"Lowest Score  : {low_name} ({low_score})")
print("========================================")
