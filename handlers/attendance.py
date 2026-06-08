from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database import get_employee_by_telegram_id, mark_attendance, get_today_status
from datetime import datetime


async def attendance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    employee = get_employee_by_telegram_id(user.id)
    if not employee:
        await update.message.reply_text("Please register first using /start.")
        return

    keyboard = [
        [
            InlineKeyboardButton("Present", callback_data="present"),
            InlineKeyboardButton("On Leave", callback_data="leave"),
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "Mark today's attendance:",
        reply_markup=reply_markup,
    )


async def attendance_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user = query.from_user
    employee = get_employee_by_telegram_id(user.id)
    if not employee:
        await query.edit_message_text("Please register first using /start.")
        return

    status = query.data
    today_str = datetime.now().strftime("%Y-%m-%d")

    success = mark_attendance(employee[0], today_str, status)

    if success:
        status_text = "Present" if status == "present" else "On Leave"
        await query.edit_message_text(
            f"Attendance marked successfully!\n\nDate: {today_str}\nStatus: {status_text}"
        )
    else:
        existing_status = get_today_status(employee[0], today_str)
        await query.edit_message_text(
            f"You have already marked attendance for today.\nToday's status: {existing_status}"
        )
