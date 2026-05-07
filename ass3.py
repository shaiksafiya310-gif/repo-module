employees = [
    "EMP001:John_Smith:Engineering:SENIOR",
    "EMP002:Sarah_Johnson:HR:MANAGER",
    "EMP003:Mike_Brown:Finance:JUNIOR",
    "EMP004:Lisa_Davis:Engineering:MANAGER",
    "EMP005:Tom_Wilson:Security:SENIOR"
]

department_access_rights = {
    "Engineering": {"LAB", "SERVER_ROOM", "OFFICE", "PARKING"},
    "HR": {"HR_OFFICE", "OFFICE", "PARKING", "MEETING_ROOM"},
    "Finance": {"FINANCE_OFFICE", "OFFICE", "PARKING"},
    "Security": {"ALL_AREAS"}
}

access_logs = [
    "EMP001:LAB:SUCCESS:09:15",
    "EMP002:HR_OFFICE:SUCCESS:09:30",
    "EMP003:SERVER_ROOM:FAILED:10:00",
    "EMP001:SERVER_ROOM:SUCCESS:10:15",
    "EMP004:LAB:SUCCESS:11:00",
    "EMP005:FINANCE_OFFICE:SUCCESS:11:30",
    "EMP002:SERVER_ROOM:FAILED:12:00",
    "EMP003:FINANCE_OFFICE:SUCCESS:14:00"
]

employee_data = {}

for emp in employees:

    data = emp.split(":")

    emp_id = data[0]
    name = data[1].replace("_", " ")
    department = data[2]
    level = data[3]

    employee_data[emp_id] = {
        "name": name,
        "department": department,
        "level": level
    }

total_attempts = 0
successful_access = 0
failed_access = 0

security_violations = []

department_report = {}

area_report = {}

for log in access_logs:

    parts = log.split(":")

    emp_id = parts[0]
    area = parts[1]
    status = parts[2]
    time = parts[3] + ":" + parts[4]

    total_attempts += 1

    employee = employee_data[emp_id]

    name = employee["name"]
    department = employee["department"]

    if status == "SUCCESS":

        successful_access += 1

        if department not in department_report:
            department_report[department] = 0

        department_report[department] += 1

    else:
        failed_access += 1

    allowed_areas = department_access_rights[department]

    if "ALL_AREAS" not in allowed_areas and area not in allowed_areas:

        violation = (
            emp_id + " (" +
            name + " - " +
            department + "): Attempted access to " +
            area
        )

        security_violations.append(violation)

  
    if area not in area_report:

        area_report[area] = {
            "total": 0,
            "success": 0,
            "failed": 0
        }

    area_report[area]["total"] += 1

    if status == "SUCCESS":
        area_report[area]["success"] += 1
    else:
        area_report[area]["failed"] += 1


print("Employee Access Control Report:\n")

print("Employee Database:\n")

for emp_id in employee_data:

    details = employee_data[emp_id]

    print(
        emp_id + ": " +
        details["name"] +
        " (" +
        details["department"] +
        " - " +
        details["level"] +
        ")"
    )

print("\nAccess Summary:\n")

print("Total Access Attempts:", total_attempts)
print("Successful Access:", successful_access)
print("Failed Access:", failed_access)

print("\nSecurity Violations Detected:\n")

for violation in security_violations:
    print(violation)

print("\nDepartment-wise Access Report:\n")

for department in department_report:

    print(
        department + ": " +
        str(department_report[department]) +
        " successful access attempts"
    )

print("\nMost Active Areas:\n")

for area in area_report:

    data = area_report[area]

    print(
        area + ": " +
        str(data["total"]) + " attempts " +
        "(" +
        str(data["success"]) + " successful, " +
        str(data["failed"]) + " failed)"
    )