from telegram import Update
from telegram.ext import ContextTypes
from database import (
    register_employee,
    get_employee_by_telegram_id,
    get_employee_attendance_summary,
    get_employee_monthly_summary,
)
from utils.leave_calculator import get_remaining_leaves
from datetime import datetime


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    telegram_id = user.id
    username = user.username or ""
    full_name = user.full_name or ""

    existing = get_employee_by_telegram_id(telegram_id)
    if existing:
        await update.message.reply_text(
            f"Welcome back, {full_name}! You are already registered."
        )
    else:
        register_employee(telegram_id, username, full_name)
        await update.message.reply_text(
            f"Welcome, {full_name}! You have been registered successfully.\n\n"
            "Available commands:\n"
            "/attendance - Mark today's attendance\n"
            "/balance - Check leave balance\n"
            "/status - View attendance summary"
        )


async def balance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    employee = get_employee_by_telegram_id(user.id)
    if not employee:
        await update.message.reply_text("Please register first using /start.")
        return

    remaining = get_remaining_leaves(employee[0])
    await update.message.reply_text(
        f"You have {remaining} leave{'s' if remaining != 1 else ''} remaining this month."
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    employee = get_employee_by_telegram_id(user.id)
    if not employee:
        await update.message.reply_text("Please register first using /start.")
        return

    total_present, total_leave = get_employee_attendance_summary(employee[0])
    remaining = get_remaining_leaves(employee[0])

    now = datetime.now()
    month_present, month_leave = get_employee_monthly_summary(
        employee[0], now.year, now.month
    )

    msg = (
        f"Attendance Summary\n\n"
        f"Total Present Days: {total_present}\n"
        f"Total Leave Days: {total_leave}\n"
        f"Remaining Leaves: {remaining}\n\n"
        f"--- {now.strftime('%B %Y')} ---\n"
        f"Present: {month_present}\n"
        f"Leave: {month_leave}"
    )
    await update.message.reply_text(msg)
