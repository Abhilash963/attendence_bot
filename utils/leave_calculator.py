from datetime import datetime
from database import get_monthly_leave_count

MAX_LEAVES_PER_MONTH = 4


def get_remaining_leaves(employee_id):
    now = datetime.now()
    used_leaves = get_monthly_leave_count(employee_id, now.year, now.month)
    remaining = MAX_LEAVES_PER_MONTH - used_leaves
    return max(0, remaining)
