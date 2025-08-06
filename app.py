import csv
import sys
import matplotlib.pyplot as plt
from jinja2 import Environment, FileSystemLoader
import os

# Function to read the CSV file and return the data
def read_csv():
    data = []
    with open('data.csv', 'r') as file:
        csv_reader = csv.reader(file)
        next(csv_reader)  # Skip header row
        for row in csv_reader:
            data.append(row)
    return data

# Function to process the student ID
def process_student(student_id):
    data = read_csv()
    student_data = []
    total_marks = 0

    for row in data:
        if row[0] == student_id:
            student_data.append(row)
            total_marks += int(row[2])

    if not student_data:
        return None, "Student ID not found."

    return student_data, total_marks

# Function to process the course ID
def process_course(course_id):
    data = read_csv()
    course_marks = []

    for row in data:
        if row[1] == course_id:
            course_marks.append(int(row[2]))

    if not course_marks:
        return None, "Course ID not found."

    average_marks = sum(course_marks) / len(course_marks)
    max_marks = max(course_marks)

    return (average_marks, max_marks), course_marks

# Function to create the histogram for course marks
def create_histogram(course_marks):
    plt.hist(course_marks, bins=10, edgecolor='black')
    plt.title('Marks Distribution')
    plt.xlabel('Marks')
    plt.ylabel('Frequency')
    plt.savefig('histogram.png')
    plt.close()

# Function to render the HTML template
def render_html(title, headers, rows, course_data=None):
    # Initialize Jinja2 environment with the current directory as the template loader
    env = Environment(loader=FileSystemLoader('.'))
    
    # Check if title is "Student Details" or "Course Details"
    if title == "Student Details":
        template = env.get_template('student_template.html')
    elif title == "Course Details":
        template = env.get_template('course_template.html')
    else:
        raise ValueError("Invalid title")

    # Render the template with provided data (headers, rows, and optional course_data)
    return template.render(title=title, headers=headers, rows=rows, course_data=course_data)

# Main function to handle command line arguments
def main():
    if len(sys.argv) != 3:
        print("Error: Invalid number of arguments.")
        return

    option = sys.argv[1]
    value = sys.argv[2]

    if option == '-s':
        student_data, total_marks = process_student(value)
        if student_data is None:
            print("Student ID not found.")
            return

        headers = ['Student ID', 'Course ID', 'Marks']
        rows = student_data
        rows.append([value, 'Total', total_marks])
        output_html = render_html("Student Details", headers, rows)

        with open('output.html', 'w') as file:
            file.write(output_html)
        print("Student details HTML page generated.")

    elif option == '-c':
        course_data, course_marks = process_course(value)
        if course_data is None:
            print("Course ID not found.")
            return

        average_marks, max_marks = course_data
        headers = ['Average Marks', 'Maximum Marks']
        rows = [[average_marks, max_marks]]

        # Create the histogram
        create_histogram(course_marks)

        output_html = render_html("Course Details", headers, rows, course_data=course_data)

        with open('output.html', 'w') as file:
            file.write(output_html)
        print("Course details HTML page generated.")

    else:
        print("Error: Invalid option. Use '-s' for student or '-c' for course.")

if __name__ == "__main__":
    main()
