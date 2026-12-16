
from datetime import date, datetime, timedelta

# Array based Employee Management System

empids = [101, 102, 103, 104, 105, 106]

names = ['Rahul', 'Bisu', 'Aditya', 'Shashank', 'Karthik', 'Sonu']

salaries = [35000, 26000, 32000, 31000, 38000, 38000]

# We will keep historical employee data even when they leave
areWorking = ['Left', 'Working', 'Working', 'Notice-Period', 'Working', 'Left']

departments = [
    'Engineering',
    'HR',
    'Engineering',
    'Finance',
    'Marketing',
    'Engineering'
]

joining_dates = [
    '2020-08-09',
    '2019-07-06',
    '2020-04-03',
    '2021-07-02',
    '2020-03-02',
    '2020-12-09'
]

leaving_dates = [
    '2022-07-06',
    None,
    None,
    None,
    None,
    '2025-08-09'
]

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


# Common date validation function
def validateDate(empid, new_date):

    if empid not in empids:
        print('Employee not exists!')
        return False

    index = empids.index(empid)

    try:
        joining_date = datetime.strptime(
            joining_dates[index], '%Y-%m-%d'
        ).date()

        this_date = datetime.strptime(
            new_date, '%Y-%m-%d'
        ).date()

        if leaving_dates[index] is None:
            leaving_date = date.today()
        else:
            leaving_date = datetime.strptime(
                leaving_dates[index], '%Y-%m-%d'
            ).date()

    except (ValueError, TypeError):
        print('Invalid date! Use YYYY-MM-DD')
        return False

    if this_date < joining_date or this_date > leaving_date:
        print('Date is outside the employee employment period!')
        return False

    return True


def addEmployee():

    try:
        date_of_joining = input('Enter Date of Joining[yyyy-mm-dd]: ')
        this_date = datetime.strptime(date_of_joining, '%Y-%m-%d').date()
    except ValueError:
        print('Input Valid Date.')
        return False

    today = date.today()
    thirty_days_ago = today - timedelta(days=30)

    if this_date < thirty_days_ago or this_date > today:
        print('Date is out of bound!')
        return False

    new_empid = max(empids) + 1
    name = input("Enter First Name: ")

    try:
        sal = int(input("Enter Salary: "))
    except ValueError:
        print('Salary is not valid.')
        return False

    joining_dates.append(date_of_joining)

    empids.append(new_empid)
    names.append(name)
    salaries.append(sal)
    areWorking.append('Working')

    return True

def getTotalEmployees():
    return len(empids)

def getActiveEmployees():
    
    count = 0

    for i in areWorking:
        if i != 'Left':
            count += 1
    return count

def getEmployeesOnNotice():

    count = 0

    for i in areWorking:
        if i == 'Notice-Period':
            count += 1
    return count

def getEmployeesLeft():

    count = 0

    for i in areWorking:
        if i == 'Left':
            count += 1

    return count    

def getDepartment(empid):

    if empid not in empids:
        print('Employee not exists!')
        return None

    index = empids.index(empid)

    if areWorking[index] == 'Left':
        print('Employee Left the company!')

    return departments[index]

def getSal(empid):

    if empid not in empids:
        print('Employee not exists!')
        return None

    index = empids.index(empid)

    if areWorking[index] == 'Left':
        print('Employee Left the company!')

    return salaries[index]


def getName(empid):

    if empid not in empids:
        print('Employee not exists!')
        return None

    index = empids.index(empid)
    return names[index]


def resignEmployee(empid, leaving_date):

    if empid not in empids:
        print('Employee not exists!')
        return False

    index = empids.index(empid)

    if areWorking[index] == 'Left':
        print('Employee already left the company!')
        return False

    if not validateDate(empid, leaving_date):
        return False

    leaving_dates[index] = leaving_date
    areWorking[index] = 'Left'

    print(f'Status Changed to Left [EmpId:{empid}]')
    return True


def salary_change(empid, newSalary, date_of_change):

    if empid not in empids:
        print('Employee not exists!')
        return None

    if newSalary <= 0:
        print('Salary is invalid!')
        return None

    index = empids.index(empid)

    if areWorking[index] == 'Left':
        print('Employee left the Company!')
        return None

    if not validateDate(empid, date_of_change):
        return None

    date_changed = datetime.strptime(
        date_of_change, '%Y-%m-%d'
    ).date()

    if salary_change_dates[index]:

        last_date_changed = datetime.strptime(
            salary_change_dates[index][-1][1], '%Y-%m-%d'
        ).date()

        if date_changed <= last_date_changed:
            print('Salary changes must be chronological!')
            return None

    salary_change_dates[index].append([newSalary, date_of_change])
    salaries[index] = newSalary

    return [newSalary, date_of_change]


def getDuration(empid):

    if empid not in empids:
        print('Employee not exists!')
        return None

    index = empids.index(empid)

    try:
        joining = datetime.strptime(
            joining_dates[index], '%Y-%m-%d'
        ).date()

        if leaving_dates[index] is None:
            leaving = date.today()
        else:
            leaving = datetime.strptime(
                leaving_dates[index], '%Y-%m-%d'
            ).date()

    except (ValueError, TypeError):
        print('Invalid date format!')
        return None

    duration = (leaving - joining).days / 365.25

    return round(duration, 2)


def print_employee_details(empid):

    if empid not in empids:
        print('Employee not exists!')
        return None

    index = empids.index(empid)

    duration = getDuration(empid)

    if duration is None:
        return None

    print(f'Name - {names[index]}')
    print(f'Salary - {salaries[index]}')
    print(f'Status - {areWorking[index]}')
    print(f'Duration: {duration:.2f} years\n')

    return [
        names[index],
        salaries[index],
        areWorking[index],
        duration
    ]


def print_employee_data():

    print('Index  EmployeeID  Name  Department  Salary  Status  Duration')

    for index, empid in enumerate(empids):
        duration = getDuration(empid)

        print(
            f'{index}  {empid}  {names[index]}  {departments[index]}'
            f'{salaries[index]}  {areWorking[index]}  {duration}'
        )


def print_salary_data(empid):

    if empid not in empids:
        print('Employee not exists!')
        return None

    index = empids.index(empid)

    salary_changes_emp = salary_change_dates[index]

    if not salary_changes_emp:
        if areWorking[index] != 'Left':
            print(
                f'Employee [EmpId:{empid}], '
                'Salary not changed since joining!'
            )
        else:
            print(f'Employee [EmpId:{empid}] left the Company!')

        return []

    print(
        f'Records of Salary Changes of Employee '
        f'[Joined on {joining_dates[index]}]:'
    )

    for salary_change_record in salary_changes_emp:
        print(
            f'Salary changed to {salary_change_record[0]} '
            f'on {salary_change_record[1]}'
        )

    print(f'Current Salary [EmpId:{empid}] = ₹{salaries[index]}')

    return salary_changes_emp


if __name__ == '__main__':
    # print_employee_details(102)
    # print_salary_data(102)
    print_employee_data()
