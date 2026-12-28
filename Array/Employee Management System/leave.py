from main import empids, areWorking, holidays,attendance, validateDate
from datetime import datetime, timedelta


leave_ids = [
    501, 502, 503, 504, 505,
    506, 507, 508, 509, 510,
    511, 512, 513, 514, 515,
    516, 517, 518, 519, 520
]

leave_empids = [
    101, 102, 101, 103, 104,
    105, 102, 106, 103, 101,
    104, 105, 106, 102, 103,
    101, 105, 104, 106, 102
]

leave_types = [
    "Casual", "Sick", "Earned", "Casual", "Sick",
    "Earned", "Casual", "Sick", "Earned", "Casual",
    "Sick", "Earned", "Casual", "Sick", "Casual",
    "Earned", "Casual", "Sick", "Earned", "Casual"
]

leave_start_dates = [
    "2026-12-24", "2026-12-25", "2026-12-28", "2026-12-26",
    "2026-12-20", "2026-12-22", "2026-12-29", "2026-12-23",
    "2026-12-15", "2026-12-30", "2026-12-18", "2026-12-19",
    "2026-12-21", "2026-12-27", "2026-12-10", "2026-12-05",
    "2026-12-12", "2026-12-08", "2026-12-14", "2026-12-31"
]

leave_end_dates = [
    "2026-12-25", "2026-12-25", "2026-12-29", "2026-12-27",
    "2026-12-20", "2026-12-24", "2026-12-30", "2026-12-23",
    "2026-12-17", "2026-12-31", "2026-12-19", "2026-12-21",
    "2026-12-22", "2026-12-27", "2026-12-12", "2026-12-07",
    "2026-12-13", "2026-12-09", "2026-12-16", "2026-12-31"
]

leave_reasons = [
    "Personal work",
    "Fever and cold",
    "Family function",
    "Personal appointment",
    "Medical checkup",
    "Visiting hometown",
    "Personal work",
    "Not feeling well",
    "Family vacation",
    "Personal commitment",
    "Fever",
    "Out of station",
    "Urgent personal work",
    "Health issue",
    "Family event",
    "Travel plans",
    "Personal work",
    "Doctor appointment",
    "Family function",
    "Personal commitment"
]

leave_rejection_reasons = [
    None,                       
    None,                       
    "Insufficient staffing",    
    None,                       
    None,                       
    None,                       
    None,                       
    None,                       
    "Project deadline conflict",
    None,                       
    None,                       
    None,                       
    None,                       
    "Leave quota exhausted",    
    None,                       
    None,                       
    None,                       
    None,                       
    "Critical team workload",   
    None                        
]

leave_status = [
    "Pending", "Approved", "Rejected", "Pending", "Approved",
    "Approved", "Pending", "Approved", "Rejected", "Pending",
    "Approved", "Cancelled", "Pending", "Rejected", "Approved",
    "Cancelled", "Pending", "Approved", "Rejected", "Pending"
]

leave_days = [
    1, 1, 2, 1, 1,
    3, 2, 1, 3, 2,
    2, 2, 2, 1, 2,
    1, 2, 2, 3, 1
]


# Function	Responsibility
# applyLeave()	Employee submits a leave request
# approveLeave()	HR approves a request
# rejectLeave()	HR rejects a request
# cancelLeave()	Employee cancels a pending request
# getLeaveHistory()	Displays employee's leave history
# getPendingLeaves()	Displays requests awaiting approval
# getLeaveBalance()	Calculates remaining leave balance


def applyLeave(empid, start_date, end_date, leave_type, reason):

    if empid not in empids:
        print("Employee does not exist!")
        return None

    emp_index = empids.index(empid)

    if areWorking[emp_index] == "Left":
        print("Employee has left the company!")
        return None

    allowed_leave_types = ["Casual", "Sick", "Earned"]

    if leave_type not in allowed_leave_types:
        print("Invalid leave type!")
        return None

    try:
        start = datetime.strptime(start_date, "%Y-%m-%d").date()
        end = datetime.strptime(end_date, "%Y-%m-%d").date()

    except ValueError:
        print("Invalid date format! Use YYYY-MM-DD.")
        return None

    if start > end:
        print("Start date cannot be after end date!")
        return None

    if not reason or not reason.strip():
        print("Leave reason cannot be empty!")
        return None

    for i in range(len(leave_ids)):

        if leave_empids[i] != empid:
            continue

        if leave_status[i] not in ["Pending", "Approved"]:
            continue

        existing_start = datetime.strptime(
            leave_start_dates[i], "%Y-%m-%d"
        ).date()

        existing_end = datetime.strptime(
            leave_end_dates[i], "%Y-%m-%d"
        ).date()

        if start <= existing_end and end >= existing_start:
            print(
                f"Leave overlaps with existing request "
                f"[Leave ID: {leave_ids[i]}]"
            )
            return None

    total_leave_days = 0
    current_date = start

    while current_date <= end:

        date_string = current_date.strftime("%Y-%m-%d")

        is_holiday = any(
            holiday[0] == date_string for holiday in holidays
        )

        is_sunday = current_date.weekday() == 6

        if not is_holiday and not is_sunday:
            total_leave_days += 1

        current_date += timedelta(days=1)

    if total_leave_days == 0:
        print("No applicable leave days in the selected period!")
        return None

    leave_id = max(leave_ids, default=500) + 1

    leave_ids.append(leave_id)
    leave_empids.append(empid)
    leave_types.append(leave_type)
    leave_start_dates.append(start_date)
    leave_end_dates.append(end_date)
    leave_reasons.append(reason.strip())
    leave_status.append("Pending")
    leave_days.append(total_leave_days)

    print(f"Leave request submitted successfully!")
    print(f"Leave ID: {leave_id}")
    print(f"Employee ID: {empid}")
    print(f"Applicable Leave Days: {total_leave_days}")
    print("Status: Pending HR Approval")

    return leave_id


def getPendingLeaves():

    countPending = 0

    if not leave_empids:
        print("No Leaves exists!")
        return None

    if all(leave_stat != "Pending" for leave_stat in leave_status):
        print("No Leaves are Pending!")
        return None

    print(
        "<------Pending Leaves List------>"
    )

    for index in range(len(leave_empids)):

        if leave_status[index] != "Pending":
            continue

        print(
            f"Leave EmpId: {leave_empids[index]}, Leave Reason: {leave_reasons[index]}"
        )
        countPending += 1

    print(
        f"Total number of Leaves Pending: {countPending}"
    )
    
    return countPending


def approveLeave(leave_id):

    if leave_id not in leave_ids:
        print("Leave Request does not exist!")
        return False

    index = leave_ids.index(leave_id)

    if leave_status[index] != "Pending":
        print(f"Cannot approve! Current Status: {leave_status[index]}")
        return False
 
    empid = leave_empids[index]

    if empid not in empids:
        print("Employee record does not exist!")
        return False

    emp_index = empids.index(empid)

    if areWorking[emp_index] == "Left":
        print("Employee has left the company!")
        return False

    start = datetime.strptime(
        leave_start_dates[index], "%Y-%m-%d"
    ).date()

    end = datetime.strptime(
        leave_end_dates[index], "%Y-%m-%d"
    ).date()

    dates_to_update = []
    current_date = start

    while current_date <= end:

        date_string = current_date.strftime("%Y-%m-%d")

        is_holiday = any(
            holiday[0] == date_string for holiday in holidays
        )

        is_sunday = current_date.weekday() == 6

        if not is_holiday and not is_sunday:

            matching_records = [
                record for record in attendance[emp_index]
                if len(record) == 2 and record[1] == date_string
            ]

            if len(matching_records) > 1:
                print(f"Duplicate attendance records found: {date_string}")
                return False

            if matching_records:
                status = matching_records[0][0]

                if status != "M":
                    print(
                        f"Attendance conflict on {date_string}: "
                        f"Current Status = {status}"
                    )
                    return False

            dates_to_update.append(date_string)

        current_date += timedelta(days=1)

    for date_string in dates_to_update:

        existing_record = next(
            (
                record for record in attendance[emp_index]
                if len(record) == 2 and record[1] == date_string
            ),
            None
        )

        if existing_record:
            existing_record[0] = "L"
        else:
            attendance[emp_index].append(["L", date_string])

    leave_status[index] = "Approved"

    print(f"Leave Request[{leave_id}] Approved Successfully!")
    print(f"Employee ID: {empid}")
    print(f"Attendance Updated for {len(dates_to_update)} Days")

    return True



def rejectLeave(leave_id, rejection_reason):

    if leave_id not in leave_ids:
        print("Leave Request does not exist!")
        return False

    index = leave_ids.index(leave_id)

    if leave_status[index] != "Pending":
        print(
            f"Cannot reject this request! "
            f"Current Status: {leave_status[index]}"
        )
        return False

    if not isinstance(rejection_reason, str) or not rejection_reason.strip():
        print("Rejection reason cannot be empty!")
        return False

    leave_status[index] = "Rejected"
    leave_rejection_reasons[index] = rejection_reason.strip()

    print("\nLeave Request Rejected Successfully!")
    print(f"Leave ID: {leave_id}")
    print(f"Employee ID: {leave_empids[index]}")
    print(f"Rejection Reason: {leave_rejection_reasons[index]}")
    print(f"Status: {leave_status[index]}")

    return True
