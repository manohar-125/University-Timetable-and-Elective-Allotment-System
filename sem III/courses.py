import csv

# Course data from the table
courses_data = [
    ['Course', 'Credit (Hours)'],
    ['DS', '2'],
    ['ALGO', '4'],
    ['C', '3'],
    ['JAVA', '3'],
    ['CN', '4'],
    ['OS', '4'],
    ['DBMS', '2']
]

# Write to CSV file
with open('courses.csv', 'w', newline='') as file:
    csv_writer = csv.writer(file)
    csv_writer.writerows(courses_data)

print("CSV file created successfully!")