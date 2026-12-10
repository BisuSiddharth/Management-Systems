from datetime import date, datetime 

#Array based Employee Managment System

empids = [101, 102, 103, 104, 105, 106]

names = ['Rahul', 'Bisu', 'Aditya', 'Shashank', 'Karthik', 'Sonu']

salaries = [10000, 12000, 16000, 20000, 21000, 23000]

# We will keep historical employee data even when they left
areWorking = ['Left', 'Working', 'Working', 'Working', 'Working', 'Left'] 

joining_dates = ['2020-08-09', '2019-07-06', '2020-04-03', '2021-07-02', '2020-03-02', '2020-12-09']

leaving_dates = ['2022-07-06', None, None, None, None, '2025-08-09']

salary_change_dates = [[[20000, '2021-06'], [25000, '2021-08'], [30000, '2021-11']], None, None, None, None, None]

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

def print_employee_details(empid):

    if empid not in empids:
        print("Employee not exists!")
        return None

    index = empids.index(empid)

    joining = datetime.strptime(joining_dates[index], "%Y-%m-%d").date()

    if leaving_dates[index] is None:
        leaving = date.today()
    else:
        leaving = datetime.strptime(leaving_dates[index], "%Y-%m-%d").date()

    duration = (leaving - joining).days / 365.25

    print(f"Name - {names[index]}")
    print(f"Salary - {salaries[index]}")
    print(f"Status - {areWorking[index]}")
    print(f"Duration: {duration:.2f} years\n")

print_employee_details(101)