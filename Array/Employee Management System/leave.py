from main import empids, validateDate

leave_ids = [501, 502, 503]
leave_empids = [101, 102, 101]
leave_types = ["Casual", "Sick", "Earned"]
leave_start_dates = ["2026-12-24", "2026-12-25", "2026-12-28"]
leave_end_dates = ["2026-12-25", "2026-12-25", "2026-12-29"]
leave_status = ["Pending", "Approved", "Rejected"]


# Function	Responsibility
# applyLeave()	Employee submits a leave request
# approveLeave()	HR approves a request
# rejectLeave()	HR rejects a request
# cancelLeave()	Employee cancels a pending request
# getLeaveHistory()	Displays employee's leave history
# getPendingLeaves()	Displays requests awaiting approval
# getLeaveBalance()	Calculates remaining leave balance

def applyLeave(empid, start_date, leave_date, leave_type, reason):
    pass
    