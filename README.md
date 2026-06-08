# Attendance Bot

Telegram bot for managing employee attendance, leaves, and daily tracking.

## Setup Instructions

### 1. Create a Telegram Bot

1. Open Telegram and search for [BotFather](https://t.me/BotFather).
2. Send `/newbot` and follow the prompts to create a new bot.
3. BotFather will give you a **token** — copy it.

### 2. Get Your Telegram User ID

1. Open Telegram and search for [@userinfobot](https://t.me/userinfobot).
2. Send `/start` — it will reply with your numeric user ID.
3. This ID will be used as `ADMIN_ID` for the `/today` admin command.

### 3. Configure Environment

1. Copy `.env.example` to `.env`:
   ```
   copy .env.example .env
   ```
2. Open `.env` and fill in:
   ```
   BOT_TOKEN=your_bot_token_here
   ADMIN_ID=your_telegram_user_id_here
   ```

### 4. Install Dependencies

```
pip install -r requirements.txt
```

### 5. Run the Bot

```
python bot.py
```

## Commands

| Command | Description |
|---------|-------------|
| `/start` | Register yourself in the system |
| `/attendance` | Mark today's attendance (Present / On Leave) |
| `/balance` | Check remaining leaves for this month |
| `/status` | View your attendance summary |
| `/today` | (Admin only) View today's attendance report |

## Leave Policy

- Each employee gets **4 leaves per month**.
- Leaves reset at the start of each month.
- Weekends are not counted.
- Unused leaves do not carry forward.

## Project Structure

```
bot.py              Main entry point
database.py         SQLite database operations
handlers/
  employee.py       /start, /balance, /status commands
  attendance.py     /attendance command with inline buttons
  admin.py          /today admin command
utils/
  leave_calculator.py  Leave balance calculation logic
requirements.txt    Python dependencies
.env.example        Environment variable template
```
