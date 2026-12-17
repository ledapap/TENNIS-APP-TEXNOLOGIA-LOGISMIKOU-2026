# ΟΛΟΙ ΟΙ ΔΡΟΜΟΙ ΟΔΗΓΟΥΝ ΣΤΑ DATABASES ΠΑΙΔΙΑ
import sys
import sqlite3
from datetime import date, timedelta                        # to convert "2026-12-05" into an actual date
from pathlib import Path                                    # to make the file path for tennis.db


FOLDER = Path(__file__).parent                              # "__file__" means the full path of this file. Path(...) turns it into a path object and .parent means "the folder this file is in"

if getattr(sys, "frozen", False):                           # sys checks info about the running program. "frozen" means for PyInstaller, that the program is running as an exe. This is to prevent the database from losing its stuff after we close the application
    save_folder = Path(sys.executable).parent
else:
    save_folder = FOLDER

DB_FILE = save_folder / "tennis.db"



# TEST CUSTOMERS
TEST_CUSTOMERS = [
    ("John", "Doe", "johnd", "password123"),
    ("Jane", "Smith", "janes", "mypassword"),
    ("Alice", "Johnson", "alicej", "alice123"),
    ("Jim", "Bookey", "tsimpouki", "mouareseinatrww")
]

# TEST BOOKINGS
TEST_BOOKINGS = [
    ("johnd", 5, "17:00"),
    ("johnd", 7, "13:00"),
    ("janes", 17, "19:00"),
    ("alicej", 3, "11:00"),
    ("tsimpouki", 5, "12:00")
]


def connect():
    conn = sqlite3.connect(DB_FILE)                         # opens database file, if it doesnt exist it creates it
    conn.execute("PRAGMA foreign_keys = ON")                # switches on foreign key checking (its off by default on sqlite). It lasts for one connection, therefore thats why we add it inside def connect so it runs every time
    return conn



def setup():
    # Run once when the application starts. Make the tables, then load the test customers if there are none yet.

    # IF NOT EXISTS means "if the table already exists, do nothing"
    conn = connect()


    # CUSTOMERS TABLE: id, first_name, last_name, username, password
    conn.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name  TEXT NOT NULL,
            username   TEXT NOT NULL UNIQUE,
            password   TEXT NOT NULL
        )
    """)


    # BOOKINGS TABLE: id, customer_id, class_date, start_time
    conn.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            booking_id  INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL REFERENCES customers(id),
            class_date  TEXT NOT NULL,
            start_time  TEXT NOT NULL,
            UNIQUE (class_date, start_time)
        )
    """)


    # check if the customers table is already filled, otherwise every run adds the test customers again (TO PROVLHMA ME TA DUPLICATE USERS POU EIXAME)
    already_filled = conn.execute("SELECT 1 FROM customers LIMIT 1").fetchone()                                     # SELECT 1: "for each row found, return 1" and then LIMIT 1: "stop after the first row". We want to see if there are stuff inside the database
    if not already_filled:                                                                                          # if already_filled is None, then we load the test customers in the database
        for customer in TEST_CUSTOMERS:                                                                             # customer = ("John", "Doe", "johnd", "password123"), one tuple fills the 4 question marks
            conn.execute(
                "INSERT INTO customers (first_name, last_name, username, password) VALUES (?, ?, ?, ?)",
                customer,
            )


        # this loop makes sure we fill the calendar with those fake bookings for the next 12 months
        today = date.today()
        for i in range(12):                                             # for 0-11
            m = today.month - 1 + i                                         # πχ για i = 1 --> m = 12 -1 + 1 = 12 (Ιανουαριος αλλα μετρημενος απο 0-11)
            year = today.year + m // 12                                     # πχ για i = 1 --> year = 2026 + 12 div 12 = 2027
            month = m % 12 + 1                                              # πχ για i = 1 --> month = 12 mod 12 + 1 = 1 (οποτε κανουμε mod και +1 για να το φερουμε στα ισια του)

            # the inner loop inserts the bookings for each month, so that we have reoccuring bookings
            for username, day, start_time in TEST_BOOKINGS:                  # this 'for' looks up customer'd id by username
                row = conn.execute(
                    "SELECT id FROM customers WHERE username = ?",
                    (username,),
                ).fetchone()
                customer_id = row[0]

                conn.execute(                                                       # and then here we insert the booking based on the customer's id
                    "INSERT INTO bookings (customer_id, class_date, start_time) VALUES (?, ?, ?)",
                    (customer_id, date(year, month, day).isoformat(), start_time),
                )

    conn.commit()
    conn.close()



def add_customer(first_name, last_name, username, password):
    """Sign up. Returns True if saved, False if the username is already taken."""
    conn = connect()
    try:
        conn.execute(
            "INSERT INTO customers (first_name, last_name, username, password) VALUES (?, ?, ?, ?)",
            (first_name, last_name, username, password),
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:                  # UNIQUE(username) said no
        return False
    finally:
        conn.close()



def username_exists(username):
    """True if someone already signed up with this username."""
    conn = connect()
    row = conn.execute(
        "SELECT 1 FROM customers WHERE username = ?",
        (username,),                                # the comma makes it a tuple with one item
    ).fetchone()
    conn.close()
    if row:
        return True
    return False



def check_login(username, password):
    """Sign in. Returns the customer's id if username + password match, otherwise None."""
    conn = connect()
    row = conn.execute(
        "SELECT id FROM customers WHERE username = ? AND password = ?",
        (username, password),
    ).fetchone()
    conn.close()
    if row:
        return row[0]
    return None



def add_booking(customer_id, class_date, start_time):
    """Book a class, e.g. add_booking(1, date(2026, 12, 5), "17:00").
    Returns True if booked, False if that time slot is already taken."""
    conn = connect()
    try:
        conn.execute(
            "INSERT INTO bookings (customer_id, class_date, start_time) VALUES (?, ?, ?)",
            (customer_id, class_date.isoformat(), start_time),   # date -> "2026-12-05"
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:                  # UNIQUE(class_date, start_time) said no
        return False
    finally:
        conn.close()


def cancel_booking(customer_id, class_date, start_time):
    """Cancel this customer's booking. Return True if one was removed."""
    conn = connect()
    try:
        cursor = conn.execute(
            """
            DELETE FROM bookings
            WHERE customer_id = ? AND class_date = ? AND start_time = ?
            """,
            (customer_id, class_date.isoformat(), start_time),
        )
        conn.commit()
        return cursor.rowcount == 1
    finally:
        conn.close()


def get_bookings():
    """All bookings in the shape the calendar already uses: {date: ["17:00  Booked by johnd", ...]}"""
    conn = connect()
    rows = conn.execute(
        """
        SELECT b.class_date, b.start_time, c.username
        FROM bookings as b
        INNER JOIN customers as c
        on c.id = b.customer_id
        ORDER BY b.class_date, b.start_time
        """
    ).fetchall()
    conn.close()

    bookings = {}
    for class_date, start_time, username in rows:
        day = date.fromisoformat(class_date)        # "2026-12-05" -> date(2026, 12, 5)
        if day not in bookings:
            bookings[day] = []
        bookings[day].append(f"{start_time}  Booked by {username}")
    return bookings



# bring back all the bookings for a single customer
def get_bookings_for_user(username):
    """to get the days where a user has booked classes for the entry search"""
    conn = connect()
    rows = conn.execute(
        """
        SELECT class_date, start_time
        FROM customers as c
        INNER JOIN bookings as b
        on c.id = b.customer_id
        WHERE username = ?
        """,(username,),
    ).fetchall()
    conn.close()

    user_bookings = {}
    for class_date, start_time in rows:                 # we need to unpack the dates and times because they look like ("2026-12-05", "17:00") from fetchall
        day = date.fromisoformat(class_date)            # "2026-12-05" -> date(2026, 12, 5)
        if day not in user_bookings:
            user_bookings[day] = []
        user_bookings[day].append(f"{start_time}  Booked")
    return user_bookings



# cancel the booking
def get_customer_bookings(customer_id, class_date):
    conn = connect()
    try:
        rows = conn.execute(
            """
            SELECT start_time FROM bookings
            WHERE customer_id = ? AND class_date = ?
            """,
            (customer_id, class_date.isoformat()),
        ).fetchall()
        return {row[0] for row in rows}
    finally:
        conn.close()