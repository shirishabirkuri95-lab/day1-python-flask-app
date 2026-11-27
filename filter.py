import csv
import json

# 1. Parse CSV
active_employees = []
with open('data.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        # Filter: Only active + salary > 50000
        if row['status'] == 'active' and int(row['salary']) > 50000:
            # Transform: Add bonus field
            row['salary'] = int(row['salary'])
            row['bonus'] = row['salary'] * 0.10
            active_employees.append(row)

# 2. Parse JSON
with open('data.json', 'r') as file:
    projects = json.load(file)

# 3. Write Summary Audit to Disk
with open('audit_summary.txt', 'w') as audit:
    audit.write("=== AUDIT SUMMARY ===\n")
    audit.write(f"Total Filtered Employees: {len(active_employees)}\n")
    audit.write(f"Total Projects: {len(projects)}\n\n")
    for emp in active_employees:
        audit.write(f"{emp['name']} - {emp['department']} - Salary: {emp['salary']} - Bonus: {emp['bonus']}\n")

print("Filtering Done! Check audit_summary.txt")
print(active_employees)
