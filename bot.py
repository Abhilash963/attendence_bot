import os
from dotenv import load_dotenv
from telegram.ext import Application, CommandHandler, CallbackQueryHandler
from database import init_db
from handlers.employee import start, balance, status
from handlers.attendance import attendance, attendance_callback
from handlers.admin import today


def main():
    load_dotenv()
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise ValueError("BOT_TOKEN not found in .env file")

    init_db()
    print("Database initialized.")

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("attendance", attendance))
    app.add_handler(CommandHandler("balance", balance))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("today", today))
    app.add_handler(CallbackQueryHandler(attendance_callback, pattern="^(present|leave)$"))

    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
