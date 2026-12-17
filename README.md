# 🎾 · · Tennis Reservations

![Python](https://img.shields.io/badge/Python-3.12-3f6b1f?style=for-the-badge&logo=python&logoColor=ecf894&labelColor=1f3a0e)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-6.0-5e8c2a?style=for-the-badge&labelColor=1f3a0e)
![SQLite](https://img.shields.io/badge/SQLite-3-7fa33a?style=for-the-badge&logo=sqlite&logoColor=ecf894&labelColor=1f3a0e)
![PyInstaller](https://img.shields.io/badge/PyInstaller-6.22-a5cb52?style=for-the-badge&labelColor=1f3a0e)

A small tennis court booking app made with Python and CustomTkinter, built as a group project for our Software Technology university class.
Sign up, pick a day on the calendar and book a one-hour slot.
Everything is saved in a local SQLite database, so your bookings are still there the next time you open the app.

## 🧃 · · Screenshots
Calendar not signed in             |  User booking search
:-------------------------:|:-------------------------:
![ui2](screenshots/ui2.jpg)  |  ![ui3](screenshots/ui3.jpg)

#### First page
![ui1](screenshots/ui1.jpg)

## 🌱 · · Features

- Sign up and sign in with your own account
- A monthly calendar that marks the days that already have bookings
- Book any free hour between 10:00 and 21:00, and cancel your own bookings
- Search a customer by username to see their booked days highlighted on the calendar
- Comes with test customers and bookings, so the calendar isn't empty the first time you open it
- Everything is kept in `tennis.db`, saved right next to the app

## 🥎 · · Download

Grab the latest version from the [Releases page](../../releases/latest), no Python needed!

- **Windows**: download `Tennis-windows.exe` and double-click it.
  If Windows shows "Windows protected your PC", click **More info → Run anyway** (the app just isn't signed).
- **Linux** (64-bit, Ubuntu 22.04 / Debian 12 or newer): download `Tennis-linux`, then make it runnable and start it:
  ```bash
  chmod +x Tennis-linux
  ./Tennis-linux
  ```

The app creates its `tennis.db` in the same folder, so keep it in a folder you won't clear out, not your Downloads.

## 🌿 · · Run from source

1. Install the dependencies (Python 3.10 or newer):

   ```bash
   pip install -r requirements.txt
   ```

2. Run the app:

   ```bash
   python assignment.py
   ```

## 🍏 · · How to use

1. Click **View our schedule** to see the calendar. Days with a dot already have bookings.
2. **Sign Up** for a new account, or **Sign In** with one of the test accounts below.
3. Click a day, pick a free time and press **Book selected time**.
4. To cancel, pick one of your booked times and press **Cancel booking**.
5. While signed in, type a username in the search bar and press **Search** to see their booked days in orange.

**Test accounts** (added the first time the app runs):

| Username | Password |
|---|---|
| `johnd` | `password123` |
| `janes` | `mypassword` |
| `alicej` | `alice123` |
| `tsimpouki` | `mouareseinatrww` |

## 💚 · · Built With

- 🐍 Python
- 🎨 [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) for the interface ([widget docs](https://customtkinter.tomschimansky.com/documentation/widgets/button))
- 🗄️ SQLite (Python's built-in `sqlite3`) for the customers and bookings
- 📦 [PyInstaller](https://pyinstaller.org/) and GitHub Actions to build the releases

## 🫛 · · Team

- [ledapap](https://github.com/ledapap)
- [vasiliss0billyy0](https://github.com/vasiliss0billyy0)
- [Gemmiee](https://github.com/Gemmiee)

## 🗺️ · · Plans

A first look at the UI:

Plans for the ui             |  Plans here too
:-------------------------:|:-------------------------:
![plans1](screenshots/plans1.jpg)  |  ![plans2](screenshots/plans2.jpg)

The database plans:

![database](screenshots/database.jpg)
