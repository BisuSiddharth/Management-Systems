
from datetime import date
import main
import attendance
import leave


def getTotalEmployees():
    return len(main.empids)


def getActiveEmployees():
    return sum(1 for status in main.areWorking if status == "Working")


def getEmployeesOnNotice():
    result = []
    for i, status in enumerate(main.areWorking):
        if status == "Notice-Period":
            result.append([main.empids[i], main.names[i]])
    return result


def getEmployeesLeft():
    result = []
    for i, status in enumerate(main.areWorking):
        if status == "Left":
            result.append([main.empids[i], main.names[i]])
    return result


def getAverageSalary():
    current = [
        main.salaries[i] for i, status in enumerate(main.areWorking)
        if status in ["Working", "Notice-Period"]
    ]
    if not current:
        return None
    return round(sum(current) / len(current), 2)


def getHighestPaidEmployee():
    eligible = [
        i for i, status in enumerate(main.areWorking)
        if status in ["Working", "Notice-Period"]
    ]
    if not eligible:
        return None
    i = max(eligible, key=lambda index: main.salaries[index])
    return [main.empids[i], main.names[i], main.salaries[i]]


def getTotalMonthlyPayroll(year, month):
    """Estimate payroll using current salaries for people employed in month.

    This simple version does not prorate joining/leaving months or calculate
    tax, deductions, overtime, or unpaid leave.
    """
    if not isinstance(year, int) or not 1 <= month <= 12:
        print("Invalid year or month.")
        return None

    first_day = date(year, month, 1)
    if month == 12:
        next_month = date(year + 1, 1, 1)
    else:
        next_month = date(year, month + 1, 1)
    last_day = date.fromordinal(next_month.toordinal() - 1)

    total = 0
    for i, empid in enumerate(main.empids):
        joined = main.parseDate(main.joining_dates[i])
        left = (
            main.parseDate(main.leaving_dates[i])
            if main.leaving_dates[i] else None
        )
        employed_in_month = joined <= last_day and (left is None or left >= first_day)
        if employed_in_month:
            total += main.salaries[i]

    return total


def getEmployeeSummary(empid):
    details = main.getEmployeeDetails(empid)
    if details is None:
        return None

    print("\n--- Salary History ---")
    main.getSalaryHistory(empid)

    print("\n--- Leave History ---")
    leave.getLeaveHistory(empid)

    print("\n--- Attendance ---")
    attendance.displayAttendance(empid)
    return True


def displayCompanyOverview():
    print("\n========== COMPANY OVERVIEW ==========")
    print(f"Total historical employee records: {getTotalEmployees()}")
    print(f"Currently Working: {getActiveEmployees()}")
    print(f"Notice Period: {len(getEmployeesOnNotice())}")
    print(f"Left: {len(getEmployeesLeft())}")

    average = getAverageSalary()
    print(f"Average current salary (active + notice): ₹{average:,.2f}" if average is not None
          else "Average salary: N/A")

    highest = getHighestPaidEmployee()
    if highest:
        print(
            f"Highest paid: {highest[1]} (ID {highest[0]}) - "
            f"₹{highest[2]:,.2f}"
        )
