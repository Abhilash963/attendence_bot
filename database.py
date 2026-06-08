import sqlite3
from datetime import datetime

DB_PATH = "attendance.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            telegram_id INTEGER UNIQUE NOT NULL,
            username TEXT,
            full_name TEXT,
            join_date TEXT NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id INTEGER NOT NULL,
            date TEXT NOT NULL,
            status TEXT NOT NULL CHECK(status IN ('present', 'leave')),
            FOREIGN KEY (employee_id) REFERENCES employees(id),
            UNIQUE(employee_id, date)
        )
    """)
    conn.commit()
    conn.close()


def register_employee(telegram_id, username, full_name):
    conn = get_connection()
    cur = conn.cursor()
    join_date = datetime.now().strftime("%Y-%m-%d")
    try:
        cur.execute(
            "INSERT INTO employees (telegram_id, username, full_name, join_date) VALUES (?, ?, ?, ?)",
            (telegram_id, username, full_name, join_date),
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def get_employee_by_telegram_id(telegram_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM employees WHERE telegram_id = ?", (telegram_id,))
    row = cur.fetchone()
    conn.close()
    return row


def mark_attendance(employee_id, date, status):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO attendance (employee_id, date, status) VALUES (?, ?, ?)",
            (employee_id, date, status),
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def get_attendance_by_date(date):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        SELECT e.telegram_id, e.full_name, a.status
        FROM attendance a
        JOIN employees e ON a.employee_id = e.id
        WHERE a.date = ?
    """,
        (date,),
    )
    rows = cur.fetchall()
    conn.close()
    return rows


def get_employee_attendance_summary(employee_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT COUNT(*) FROM attendance WHERE employee_id = ? AND status = 'present'",
        (employee_id,),
    )
    total_present = cur.fetchone()[0]
    cur.execute(
        "SELECT COUNT(*) FROM attendance WHERE employee_id = ? AND status = 'leave'",
        (employee_id,),
    )
    total_leave = cur.fetchone()[0]
    conn.close()
    return total_present, total_leave


def get_monthly_leave_count(employee_id, year, month):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """SELECT date FROM attendance
           WHERE employee_id = ? AND status = 'leave'
           AND strftime('%Y', date) = ? AND strftime('%m', date) = ?""",
        (employee_id, str(year), f"{month:02d}"),
    )
    dates = cur.fetchall()
    conn.close()
    count = 0
    for (date_str,) in dates:
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        if dt.weekday() < 5:
            count += 1
    return count


def get_all_employees():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT telegram_id, full_name FROM employees")
    rows = cur.fetchall()
    conn.close()
    return rows


def get_employee_monthly_summary(employee_id, year, month):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """SELECT COUNT(*) FROM attendance
           WHERE employee_id = ? AND status = 'present'
           AND strftime('%Y', date) = ? AND strftime('%m', date) = ?""",
        (employee_id, str(year), f"{month:02d}"),
    )
    month_present = cur.fetchone()[0]
    cur.execute(
        """SELECT COUNT(*) FROM attendance
           WHERE employee_id = ? AND status = 'leave'
           AND strftime('%Y', date) = ? AND strftime('%m', date) = ?""",
        (employee_id, str(year), f"{month:02d}"),
    )
    month_leave = cur.fetchone()[0]
    conn.close()
    return month_present, month_leave


def get_today_status(employee_id, date):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT status FROM attendance WHERE employee_id = ? AND date = ?",
        (employee_id, date),
    )
    row = cur.fetchone()
    conn.close()
    return row[0] if row else None
