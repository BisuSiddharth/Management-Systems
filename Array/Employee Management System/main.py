from datetime import date, datetime 

#Array based Employee Managment System

empids = [101, 102, 103, 104, 105, 106]

names = ['Rahul', 'Bisu', 'Aditya', 'Shashank', 'Karthik', 'Sonu']

salaries = [10000, 12000, 16000, 20000, 21000, 23000]

# We will keep historical employee data even when they left
areWorking = ['Left', 'Working', 'Working', 'Notice-Period', 'Working', 'Left'] 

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

def updateEmployeeStatusToLeft(empid, leaving_date):

    if empid not in empids:
        print('Employee not exists!')
        return False

    index = empids.index(empid)

    if areWorking[index] != 'Left':

        joining_date = datetime.strptime(joining_dates[index], '%Y-%m-%d').date()

        try:
            leaving_date_formatted = datetime.strptime(leaving_date, '%Y-%m-%d').date()
        except ValueError:
            print("Invalid date format! Use YYYY-MM-DD")
            return False

        if leaving_date_formatted < joining_date or leaving_date_formatted > date.today():
            print("Date of leaving is Invalid!")
            return False
        
        if leaving_dates[index]:
            print('Leaving date will be Updated!')

        leaving_dates[index] = leaving_date
        areWorking[index] = 'Left'
        print(f"Status Changed to Left[EmpId:{empid}]")
        return True

    else:
        print('Employee already left the company!')
        return False

def salary_change(empid, newSalary, date_of_change):

    if empid not in empids:
        print("Employee not exits!")
        return None

    if newSalary <= 0:
        print("Salary is absurd!")
        return None

    index = empids.index(empid)

    if areWorking[index] == 'Left':
        print("Employee left the Company!")
        return None

    joining_date = datetime.strptime(joining_dates[index], '%Y-%m-%d').date()
    date_changed = datetime.strptime(date_of_change, '%Y-%m-%d').date()

    if date_changed <= joining_date:
        print("Date is invalid to change the Salary")
        return None

    if date_changed > date.today():
        print("Future salary changes are not allowed!")
        return None

    if salary_change_dates[index]:

        last_date_changed = datetime.strptime(salary_change_dates[index][-1][1], '%Y-%m-%d').date()

        if date_changed <= last_date_changed:
            print("Salary changes must be chronological!")
            return None

    salary_change_dates[index].append([newSalary, date_of_change])
    salaries[index] = newSalary

    return [newSalary, date_of_change]

    

def getDuration(empid):

    if empid not in empids:
        print("Employee not exits!")
        return None

    index = empids.index(empid)

    joining = datetime.strptime(joining_dates[index], "%Y-%m-%d").date()
    
    if leaving_dates[index] is None:
        leaving = date.today()
    else:
        leaving = datetime.strptime(leaving_dates[index], "%Y-%m-%d").date()

    duration = (leaving - joining).days / 365.25

    return round(duration, 2)

def print_employee_details(empid):

    if empid not in empids:
        print("Employee not exists!")
        return None

    index = empids.index(empid)

    duration = getDuration(empid, joining_dates[index], leaving_dates[index])

    print(f"Name - {names[index]}")
    print(f"Salary - {salaries[index]}")
    print(f"Status - {areWorking[index]}")
    print(f"Duration: {duration:.2f} years\n")

    return [names[index], salaries[index], areWorking[index], round(duration,2)]

def print_employee_data():

    print('Index  EmployeeID  Name  Salary  Status  Duration')

    for index, empid in enumerate(empids):
        print(f"{index}  {empid}  {names[index]}  {salaries[index]}  {areWorking[index]}  {getDuration(empid)}")

print_employee_data()