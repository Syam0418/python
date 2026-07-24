employees = {
    101: {
        "name": "Naresh",
        "position": "Software Engineer",
        "salary": 80000
    },
    102: {
        "name": "chandu",
        "position": "Project Manager",
        "salary": 95000
    },
    103: {
        "name": "Satya",
        "position": "UX Designer",
        "salary": 75000
    }
}

employee_id = int(input("Enter employee ID: "))

print(f"Details for employee {employee_id}: {employees[employee_id]}")

# Updating an employee's salary
employees[101]["salary"] = 85000

print(f"Updated salary for Naresh: {employees[101]['salary']}")
