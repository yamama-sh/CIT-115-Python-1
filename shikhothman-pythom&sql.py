# Name: Yamama shikh othman
# Assignment: SQL and Python

# Reflection: Share what did you like about this assignment?
# [span_2](start_span)I liked learning how to connect Python with a database to organize data from text files[span_2](end_span).

# Share what you struggled with?
# [span_3](start_span)I struggled with skipping the first line of the files and making sure the data does not repeat[span_3](end_span).

# In your own words describe how decoration works & how does it help coders write better code?
# [span_4](start_span)Decoration means making the output look clean and organized[span_4](end_span). [span_5](start_span)It helps others read and understand the results easily[span_5](end_span).

# In your own words how does the DDL and DML Statements work and how you used them?
# [span_6](start_span)[span_7](start_span)I used DDL (CREATE) to build the tables and DML (INSERT, SELECT) to add and show the data[span_6](end_span)[span_7](end_span).

# In your own words describe how the SQL Select Joins work in your code?
# [span_8](start_span)Joins connect different tables using a common column, like EmployeeID or Year, to see all data together[span_8](end_span).

# Share exactly 2 things you learned on this assignment:
# 1. [span_9](start_span)How to create and manage a SQLite database using Python[span_9](end_span).
# 2. [span_10](start_span)How to use SQL Joins to compare values from different files[span_10](end_span).
import sqlite3

connection = sqlite3.connect('Assignment.db')
cursor = connection.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS Employee (EmployeeID INT, Name TEXT)")
cursor.execute("CREATE TABLE IF NOT EXISTS Pay (EmployeeID INT, Year INT, Earnings REAL)")
cursor.execute("CREATE TABLE IF NOT EXISTS SocialSecurityMin (Year INT, Minimum REAL)")

cursor.execute("SELECT COUNT(*) FROM Employee")
count = cursor.fetchone()[0]

if count == 0:
    file1 = open('Employee.txt', 'r')
    next(file1)
    for line in file1:
        data = line.strip().split(',')
        cursor.execute("INSERT INTO Employee VALUES (?, ?)", (data[0], data[1]))
    file1.close()

    file2 = open('Pay.txt', 'r')
    next(file2)
    for line in file2:
        data = line.strip().split(',')
        cursor.execute("INSERT INTO Pay VALUES (?, ?, ?)", (data[0], data[1], data[2]))
    file2.close()

    file3 = open('SocialSecurityMinimum.txt', 'r')
    next(file3)
    for line in file3:
        data = line.strip().split(',')
        cursor.execute("INSERT INTO SocialSecurityMin VALUES (?, ?)", (data[0], data[1]))
    file3.close()

    connection.commit()

sql_query = """
SELECT Employee.Name, Pay.Year, Pay.Earnings, SocialSecurityMin.Minimum
FROM Employee
JOIN Pay ON Employee.ID = Pay.EmployeeID
JOIN SocialSecurityMin ON Pay.Year = SocialSecurityMin.Year
"""

cursor.execute(sql_query)
all_records = cursor.fetchall()

print("Employee Name        Year    Earnings    Minimum    Include")
print("-" * 65)

for record in all_records:
    emp_name = record[0]
    year = record[1]
    earnings = record[2]
    minimum = record[3]
    
    if earnings >= minimum:
        include = "Yes"
    else:
        include = "No"
        
    print(f"{emp_name:<20} {year:<7} {earnings:<11} {minimum:<10} {include}")

connection.close()
