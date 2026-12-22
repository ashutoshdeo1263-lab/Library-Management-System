# Library Management System

A desktop-based Library Management System developed using Python, Tkinter, and SQLite. It provides a graphical interface to manage books, students, book issuing, returns, and transaction records.

## Features

- **Dashboard:** Displays library statistics.
- **Book Management:** Add, view, search, edit, and delete books.
- **Student Management:** Add, view, search, edit, and delete student records.
- **Issue Books:** Issue available books to registered students.
- **Return Books:** Record book returns and update available quantities.
- **Transaction History:** View and filter issued and returned book records.
- **Input Validation:** Validates user input and handles errors.
- **Dark Theme:** User-friendly graphical interface.

## Technologies Used

- Python
- Tkinter
- SQLite
- SQL

## Project Structure

```text
Library_Management_System/
│
├── main.py
├── gui.py
├── database.py
├── books.py
├── students.py
├── transactions.py
├── README.md
└── .gitignore
```

## How to Run

1. Install Python on your computer.
2. Download or clone this repository.
3. Open the project folder in VS Code or a terminal.
4. Run:

```bash
python main.py
```

The application initializes its SQLite database automatically when launched.

## Database

The project uses SQLite to store book details, student information, and transaction records.

## Author

**Ashutosh Anand**

B.Tech – Computer Science and Engineering

## Application Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Books Management
![Books Management](screenshots/books.png)

### Students Management
![Students Management](screenshots/students.png)

### Issue and Return
![Issue and Return](screenshots/issue-return.png)

### Transaction History
![Transaction History](screenshots/transactions.png)