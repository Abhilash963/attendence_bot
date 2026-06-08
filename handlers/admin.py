import os
from telegram import Update
from telegram.ext import ContextTypes
from database import get_all_employees, get_attendance_by_date
from datetime import datetime


async def today(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    admin_id = int(os.getenv("ADMIN_ID", "0"))

    if user.id != admin_id:
        await update.message.reply_text("You are not authorized to use this command.")
        return

    today_str = datetime.now().strftime("%Y-%m-%d")
    records = get_attendance_by_date(today_str)

    present = [r for r in records if r[2] == "present"]
    on_leave = [r for r in records if r[2] == "leave"]

    all_employees = get_all_employees()
    marked_ids = {r[0] for r in records}
    not_marked = [e for e in all_employees if e[0] not in marked_ids]

    msg = f"Attendance for {today_str}\n\n"

    msg += f"Present ({len(present)}):\n"
    if present:
        for _, name, _ in present:
            msg += f"  - {name}\n"
    else:
        msg += "  None\n"

    msg += f"\nOn Leave ({len(on_leave)}):\n"
    if on_leave:
        for _, name, _ in on_leave:
            msg += f"  - {name}\n"
    else:
        msg += "  None\n"

    msg += f"\nNot Marked ({len(not_marked)}):\n"
    if not_marked:
        for _, name in not_marked:
            msg += f"  - {name}\n"
    else:
        msg += "  None\n"

    await update.message.reply_text(msg)
