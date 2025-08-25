import csv
import os

class EmployeeManager:

    def __init__(self, filename='employees.csv'):
        self.filename = filename
        self.employees = {}
        self.load_employees_from_csv()

    def load_employees_from_csv(self):
    
        if not os.path.exists(self.filename):
            return

        with open(self.filename, mode='r', newline='', encoding='utf-8') as f:
            reader = csv.DictReader(file)
            for row in reader:
                self.employees[row['ID']] = row

    def save_employees_to_csv(self):
    
        if not self.employees:
            # If no employees, create an empty file with headers
            with open(self.filename, mode='w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(file, fieldnames=['ID', 'Name', 'Position', 'Salary', 'Email'])
                writer.writeheader()
            return

        fieldnames = ['ID', 'Name', 'Position', 'Salary', 'Email']
        with open(self.filename, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for employee_id, data in self.employees.items():
                writer.writerow(data)

    def add_employee(self):
        
        print(" Add New Employee")
        employee_id = input("Enter Employee ID: ").strip()

        if employee_id in self.employees:
            print("Error: An employee with this ID already exists.")
            return

        name = input("Enter Name: ").strip()
        position = input("Enter Position: ").strip()
        
        while True:
            salary = input("Enter Salary: ").strip()
            if salary.replace('.', '', 1).isdigit():
                break
            else:
                print("Error: Salary must be a number.")
        
        email = input("Enter Email: ").strip()

        self.employees[employee_id] = {
            'ID': employee_id,
            'Name': name,
            'Position': position,
            'Salary': salary,
            'Email': email
        }
        self.save_employees_to_csv()
        print(f"Employee {name} added successfully!")

    def view_all_employees(self):
    
        print("All Employees")
        if not self.employees:
            print("No employees found.")
            return

        for employee_id, data in self.employees.items():
            print(f"ID: {data['ID']}, Name: {data['Name']}, Position: {data['Position']}, Salary: {data['Salary']}, Email: {data['Email']}")
            print("-" * 30)

    def update_employee(self):
        
        print("\nUpdate Employee ")
        employee_id = input("Enter Employee ID to update: ").strip()

        if employee_id not in self.employees:
            print("Error: Employee not found.")
            return

        print("Leave a field blank to keep the current value.")
        
        current_data = self.employees[employee_id]
        
        new_name = input(f"Enter new Name (Current: {current_data['Name']}): ").strip()
        if new_name:
            current_data['Name'] = new_name

        new_position = input(f"Enter new Position (Current: {current_data['Position']}): ").strip()
        if new_position:
            current_data['Position'] = new_position

        new_salary = input(f"Enter new Salary (Current: {current_data['Salary']}): ").strip()
        if new_salary:
            if new_salary.replace('.', '', 1).isdigit():
                current_data['Salary'] = new_salary
            else:
                print("Invalid salary format. Keeping old value.")

        new_email = input(f"Enter new Email (Current: {current_data['Email']}): ").strip()
        if new_email:
            current_data['Email'] = new_email
        
        self.save_employees_to_csv()
        print(f"Employee {employee_id} updated successfully!")

    def delete_employee(self):
    
        print("Delete Employee")
        employee_id = input("Enter Employee ID to delete: ").strip()

        if employee_id not in self.employees:
            print("Error: Employee not found.")
            return

        del self.employees[employee_id]
        self.save_employees_to_csv()
        print(f"Employee {employee_id} deleted successfully.")

    def search_employee(self):

        print("Search Employee")
        employee_id = input("Enter Employee ID to search: ").strip()

        if employee_id in self.employees:
            data = self.employees[employee_id]
            print("\nEmployee Found:")
            print(f"ID: {data['ID']}")
            print(f"Name: {data['Name']}")
            print(f"Position: {data['Position']}")
            print(f"Salary: {data['Salary']}")
            print(f"Email: {data['Email']}")
        else:
            print("Error: Employee not found.")

def main():
    """Main function to run the employee management system."""
    manager = EmployeeManager()
    
    while True:
        print("\n" + "="*40)
        print("     Employee Data Management System")
        print("="*40)
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Search Employee")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '1':
            manager.add_employee()
        elif choice == '2':
            manager.view_all_employees()
        elif choice == '3':
            manager.update_employee()
        elif choice == '4':
            manager.delete_employee()
        elif choice == '5':
            manager.search_employee()
        elif choice == '6':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()
    