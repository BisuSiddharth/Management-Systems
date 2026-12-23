from datetime import date, datetime

empids = [101,
          102,
          103,
          104,
          105,
          106]

names = ['Rahul',
         'Bisu', 
         'Aditya', 
         'Shashank', 
         'Karthik', 
         'Sonu']

salaries = [35000,
            26000, 
            32000, 
            31000, 
            38000, 
            38000]

# We will keep historical employee data even when they left
areWorking = ['Left', 
              'Working', 
              'Working', 
              'Notice-Period', 
              'Working', 
              'Left'] 

joining_dates = ['2020-08-09', 
                 '2019-07-06', 
                 '2020-04-03', 
                 '2021-07-02', 
                 '2020-03-02', 
                 '2020-12-09']

leaving_dates = ['2022-07-06', 
                 None, 
                 None, 
                 None, 
                 None, 
                 '2025-08-09']

salary_change_dates = [
    [
        [15000, '2020-08-09'],
        [20000, '2021-06-01'],
        [25000, '2021-08-01'],
        [30000, '2021-11-01'],
        [35000, '2022-04-01']
    ],

    [
        [12000, '2019-07-06'],
        [15000, '2020-07-06'],
        [18000, '2022-01-01'],
        [22000, '2024-01-01'],
        [26000, '2025-07-01']
    ],

    [
        [16000, '2020-04-03'],
        [19000, '2021-04-03'],
        [23000, '2022-04-03'],
        [28000, '2024-04-03'],
        [32000, '2025-04-03']
    ],

    [
        [20000, '2021-07-02'],
        [23000, '2022-07-02'],
        [27000, '2023-07-02'],
        [31000, '2025-01-01']
    ],

    [
        [21000, '2020-03-02'],
        [24000, '2021-03-02'],
        [28000, '2022-03-02'],
        [33000, '2024-03-02'],
        [38000, '2025-03-02']
    ],

    [
        [23000, '2020-12-09'],
        [26000, '2021-12-09'],
        [30000, '2022-12-09'],
        [34000, '2024-01-01'],
        [38000, '2025-01-01']
    ]
]

attendance = [
    [
        ['P', '2020-08-09'],
        ['P', '2020-08-10'],
        ['A', '2020-08-11'],
        ['P', '2020-08-12'],
        ['P', '2020-08-13'],
        ['L', '2020-08-14'],
        ['P', '2020-08-15'],
        ['P', '2020-08-16'],
        ['A', '2020-08-17'],
        ['P', '2020-08-18']
    ],

    [
        ['P', '2019-07-06'],
        ['P', '2019-07-07'],
        ['P', '2019-07-08'],
        ['A', '2019-07-09'],
        ['P', '2019-07-10'],
        ['L', '2019-07-11'],
        ['P', '2019-07-12'],
        ['P', '2019-07-13'],
        ['P', '2019-07-14'],
        ['A', '2019-07-15']
    ],

    [
        ['P', '2020-04-03'],
        ['A', '2020-04-04'],
        ['P', '2020-04-05'],
        ['P', '2020-04-06'],
        ['L', '2020-04-07'],
        ['P', '2020-04-08'],
        ['P', '2020-04-09'],
        ['P', '2020-04-10'],
        ['A', '2020-04-11'],
        ['P', '2020-04-12']
    ],

    [
        ['P', '2021-07-02'],
        ['P', '2021-07-03'],
        ['A', '2021-07-04'],
        ['P', '2021-07-05'],
        ['P', '2021-07-06'],
        ['L', '2021-07-07'],
        ['P', '2021-07-08'],
        ['A', '2021-07-09'],
        ['P', '2021-07-10'],
        ['P', '2021-07-11']
    ],

    [
        ['P', '2020-03-02'],
        ['P', '2020-03-03'],
        ['A', '2020-03-04'],
        ['P', '2020-03-05'],
        ['L', '2020-03-06'],
        ['P', '2020-03-07'],
        ['P', '2020-03-08'],
        ['P', '2020-03-09'],
        ['A', '2020-03-10'],
        ['P', '2020-03-11']
    ],

    [
        ['P', '2020-12-09'],
        ['A', '2020-12-10'],
        ['P', '2020-12-11'],
        ['P', '2020-12-12'],
        ['P', '2020-12-13'],
        ['L', '2020-12-14'],
        ['P', '2020-12-15'],
        ['P', '2020-12-16'],
        ['A', '2020-12-17'],
        ['P', '2020-12-18']
    ]
]

holidays = [
    ["2025-01-26", "Republic Day"],
    ["2025-03-14", "Holi"],
    ["2025-08-15", "Independence Day"],
    ["2025-10-02", "Gandhi Jayanti"]
]

from main import validateDate

def isValidAttendance(status):
    return status in ['P', 'A', 'L', 'H']

def updateAttendance(empid, newStatus, date_of_change):

    if empid not in empids:
        print('Employee not exists!')
        return False

    if not isValidAttendance(newStatus):
        print('Invalid attendance status!')
        return False

    if not validateDate(empid, date_of_change):
        print("Date is invalid for Employee's timeline")
        return False

    index = empids.index(empid)
    attendance_emp = attendance[index]

    for record in attendance_emp:
        if record[1] == date_of_change:
            record[0] = newStatus
            print("Record Updated! Thanks HR")
            return True

    attendance[index].append([newStatus, date_of_change])
    return True

def getEmployeesByAttendanceStatus(date, status):

    employees = []

    for index, records in enumerate(attendance):

        if areWorking[index] == 'Left':
            continue #next employee

        for record in records:

            if record[1] == date and record[0] == status:
                employees.append([empids[index], names[index]])
                
        return employees

def markAttendance(empid, newDate, Status):

    if empid not in empids:
        print('Employee not exists!')
        return None

    if not isValidAttendance(Status) or Status != 'M':
        print('Invalid attendance status!')
        return None

    if not validateDate(empid, newDate):
        print("Date is invalid for Employee's timeline")
        return None

    index = empids.index(empid)

    if any(record[1] == newDate for record in attendance[index]):
        print('Attendance already exists on the following date!')
        return None

    attendance[index].append([Status, newDate])
    return [Status, newDate]
    
# always try to simplify your loops in functions to make to understandable for others.

def getAttendancePercentage(empid, month):

    if empid not in empids:
        print('Employee not exists!')
        return None

    index = empids.index(empid)

    if areWorking[index] == 'Left':
        print('Employee Left the Company!')
        return None

    records = attendance[index]

    present = 0
    absent = 0

    for record in records:

        if record[1][:7] != month or record[0] not in ['A', 'P']:
            continue

        if record[0] == 'A':
            absent += 1
        else:
            present += 1

    total_working_days = present + absent

    if total_working_days == 0:
        print("Employee didn't had any working day in that month!")
        return None

    percentage = round(100 * (present / total_working_days), 2)

    print(f'Employee[EmpId:{empid}] Attendance = {percentage}%')
    return percentage

def getMonthlyAttendance(empid, month):

    if empid not in empids:
        print('Employee not exists!')
        return None

    index = empids.index(empid)

    if areWorking[index] == 'Left':
        print('Employee Left the Company!')
        return None

    records = attendance[index]
    month_records = []

    print(f"Employee ID: {empid}")
    print(f"Month: {month}")
    print("Date  Status")

    for record in records:

        if record[1][:7] != month:
            continue
        
        month_records.append(record)
        print(f'{record[1]}  {record[0]}')

    if not month_records:
            print(f"Month[{month}]'s records of Employee[EmpId:{empid}] doesn't exists!")
            return None
    
    return month_records

def getYearlyAttendance(empid, year):

    if not empid in empids:
        print('Employee not exists!')
        return None

    index = empids.index(empid)

    if areWorking[index] == 'Left':
        print("Employee Left the Company!")
        return None

    records = attendance[index]
    year_records = []

    print(f"Employee ID: {empid}")
    print(f"Year: {year}")
    print("Date  Status")

    for record in records:

        if record[1][:4] != year:
            continue

        year_records.append(record)
        print(f"{record[1]}  {record[0]}")

    if not year_records:
        print(f"Year[{year}]'s records of Employee[EmpId:{empid}] doesn't exists!")
        return None

    return year_records

def getMissingAttendance(date):

    employee_missed = []

    for index, records in enumerate(attendance):

        if areWorking[index] == 'Left':
            continue

        for record in records:

            if record[1] == date and record[0] == 'M':
                employee_missed.append([empids[index], names[index]])
                break

    if not employee_missed:
        print("No missing records found!")
        return None

    return employee_missed


def displayCompanyAttendance(date):

    if any(holiday[0] == date for holiday in holidays):
        print(f"Date[{date}] was a Holiday!")
        return None

    Left = 0
    werePresent = 0
    wereAbsent = 0
    wereOnLeave = 0
    Pending = 0
    Missing = 0
    Anomalies = 0

    for index, records in enumerate(attendance):

        if areWorking[index] == 'Left':
            Left += 1
            continue

        is_found = False

        for record in records:

            # Malformed record: cannot reliably identify its date
            if len(record) != 2:
                continue

            if record[1] != date:
                continue

            is_found = True

            if record[0] == 'P':
                werePresent += 1

            elif record[0] == 'A':
                wereAbsent += 1

            elif record[0] == 'L':
                wereOnLeave += 1

            elif record[0] == 'M':
                Pending += 1

            else:
                print(
                    f"Anomaly detected at Employee[EmpId:{empids[index]}] "
                    f"for date {date}"
                )
                Anomalies += 1

            break

        if not is_found:
            Missing += 1

    Active = len(empids) - Left

    print(f"\nAttendance Summary of Date[{date}]")
    print("<--- Number of Employees --->")
    print(f"Active Employees = {Active}")
    print(f"Were Present = {werePresent}")
    print(f"Were Absent = {wereAbsent}")
    print(f"Were on Leave = {wereOnLeave}")
    print(f"Pending Verification = {Pending}")
    print(f"Missing = {Missing}")
    print(f"Anomalies = {Anomalies}")

    return [
        werePresent,
        wereAbsent,
        wereOnLeave,
        Pending,
        Missing,
        Anomalies
    ]


def print_attendance_report(empid):
    if empid not in empids:
        print('Employee not exists!')
        return None

    index = empids.index(empid)

    attendance_emp = attendance[index]

    if not attendance_emp:
        print("Employee don't have any records!")
        return None

    present = 0
    absent = 0
    leave = 0
    holiday = 0
    missing = 0

    for record in attendance_emp:
        if record[0] == 'P':
            present += 1
        elif record[0] == 'A':
            absent += 1
        elif record[0] == 'L':
            leave += 1
        elif record[0] == 'H':
            holiday += 1
        else:
            missing += 1

    total_working_days = present + absent

    print('----------------')
    print(f'Total Working Days: {total_working_days}')
    
    if total_working_days == 0:
        print("Employee not yet have an applicable working day!")
    else:
        print(f'Present Percentage : {round(100 * present / total_working_days, 2)}')
        print(f'Absent Percentage : {round(100 * absent / total_working_days, 2)}')
    print(f'Number of Leaves : {leave}')
    print(f"Number of Holidays : {holiday}")
    print(f'Number of missing attendance dates : {missing}')
    print('----------------')

if __name__ == '__main__':
    getAttendancePercentage(102, '2019-07')




