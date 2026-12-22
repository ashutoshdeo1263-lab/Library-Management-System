
import tkinter as tk
from tkinter import ttk, messagebox
from books import add_book, view_books, search_book, delete_book, update_book
from students import (
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student
)
from database import get_dashboard_stats

# Main application window
from transactions import issue_book, return_book, view_transactions
root = tk.Tk()
root.title("Library Management System")
root.geometry("1200x750")
root.minsize(1000, 650)

# Theme colors
BG_COLOR = "#151B2B"
SIDEBAR_COLOR = "#1E293B"
CARD_COLOR = "#263449"
TEXT_COLOR = "#FFFFFF"
ACCENT_COLOR = "#3B82F6"

root.configure(bg=BG_COLOR)

# Main content area
main_area = tk.Frame(root, bg=BG_COLOR)
main_area.pack(side="right", fill="both", expand=True)


# Clear and display a new page
def clear_page():
    for widget in main_area.winfo_children():
        widget.destroy()


# Dashboard page
def show_dashboard():
    clear_page()

    tk.Label(
        main_area,
        text="Library Dashboard",
        font=("Arial", 25, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    ).pack(anchor="w", padx=35, pady=20)

    tk.Label(
        main_area,
        text="Welcome to your Library Management System!",
        font=("Arial", 13),
        bg=BG_COLOR,
        fg="#AAB4C5"
    ).pack(anchor="w", padx=35, pady=5)

    # Get dashboard statistics
    total_books, total_students, available_books, issued_books = get_dashboard_stats()

    # Statistics cards frame
    stats_frame = tk.Frame(main_area, bg=BG_COLOR)
    stats_frame.pack(fill="x", padx=35, pady=30)

    stats = [
        ("Total Books", total_books, "#3B82F6"),
        ("Total Students", total_students, "#8B5CF6"),
        ("Available Books", available_books, "#16A34A"),
        ("Currently Issued", issued_books, "#D97706")
    ]

    for title, value, color in stats:
        card = tk.Frame(
            stats_frame,
            bg=CARD_COLOR,
            padx=20,
            pady=20
        )
        card.pack(side="left", fill="both", expand=True, padx=8)

        tk.Label(
            card,
            text=title,
            font=("Arial", 12, "bold"),
            bg=CARD_COLOR,
            fg="#AAB4C5"
        ).pack()

        tk.Label(
            card,
            text=str(value),
            font=("Arial", 25, "bold"),
            bg=CARD_COLOR,
            fg=color
        ).pack(pady=10)

# Books page

def show_books():
    clear_page()

    # Page heading
    tk.Label(
        main_area,
        text="Book Management",
        font=("Arial", 25, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    ).pack(anchor="w", padx=35, pady=20)

    # Add book form
    form = tk.Frame(main_area, bg=CARD_COLOR)
    form.pack(fill="x", padx=35, pady=10)

    tk.Label(
        form,
        text="Add New Book",
        font=("Arial", 16, "bold"),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    ).grid(row=0, column=0, columnspan=4, padx=10, pady=12)

    fields = ["Title", "Author", "Category", "Quantity"]
    entries = {}
    selected_book_id = [None]

    for i, field in enumerate(fields):
        tk.Label(
            form,
            text=field,
            bg=CARD_COLOR,
            fg=TEXT_COLOR
        ).grid(row=1, column=i, padx=8, pady=5)

        entry = tk.Entry(form, width=18)
        entry.grid(row=2, column=i, padx=8, pady=8)

        entries[field] = entry

    # Status message
    message = tk.Label(
        form,
        text="",
        bg=CARD_COLOR,
        fg="#4ADE80"
    )
    message.grid(row=4, column=0, columnspan=4, pady=5)

    # Book table
    columns = ("ID", "Title", "Author", "Category", "Quantity")

    tree = ttk.Treeview(
        main_area,
        columns=columns,
        show="headings"
    )

    for column in columns:
        tree.heading(column, text=column)
        tree.column(column, width=140)

    tree.pack(fill="both", expand=True, padx=35, pady=15)

    # Refresh book list
    def refresh_books(data=None):
        for item in tree.get_children():
            tree.delete(item)

        books = view_books() if data is None else data

        for book in books:
            tree.insert("", "end", values=book)


    # Add book
    def save_book():
        title = entries["Title"].get().strip()
        author = entries["Author"].get().strip()
        category = entries["Category"].get().strip()
        quantity = entries["Quantity"].get().strip()

        if not title or not author or not quantity:
            message.config(
                text="Title, Author and Quantity are required.",
                fg="#F87171"
            )
            return

        try:
            quantity = int(quantity)

            if quantity <= 0 and selected_book_id[0] is None:
                message.config(
                    text="Quantity must be greater than zero when adding a book.",
                    fg="#F87171"
                )
                return

            if quantity < 0:
                raise ValueError

            if selected_book_id[0] is not None:
                update_book(
                    selected_book_id[0],
                    title,
                    author,
                    category,
                    quantity
                )
                selected_book_id[0] = None
                message.config(
                    text="Book updated successfully!",
                    fg="#4ADE80"
                )
            else:
                add_book(title, author, category, quantity)
                message.config(
                    text="Book added successfully!",
                    fg="#4ADE80"
                )

            for entry in entries.values():
                entry.delete(0, tk.END)

            refresh_books()

        except ValueError:
            message.config(
                text="Quantity must be a non-negative whole number.",
                fg="#F87171"
            )

        except Exception as error:
            message.config(
                text=f"Error: {error}",
                fg="#F87171"
            )

    # Save Book button
    tk.Button(
        form,
        text="Save Book",
        command=save_book,
        bg=ACCENT_COLOR,
        fg=TEXT_COLOR,
        relief="flat",
        padx=20,
        pady=7,
        cursor="hand2"
    ).grid(row=3, column=0, columnspan=4, pady=10)
    # Search section
    search_frame = tk.Frame(main_area, bg=BG_COLOR)
    search_frame.pack(fill="x", padx=35, pady=5)

    search_entry = tk.Entry(search_frame, width=35)
    search_entry.pack(side="left", padx=5)

    search_entry.insert(0, "Search title or author")

    def perform_search():
        keyword = search_entry.get().strip()

        if keyword == "Search title or author":
            keyword = ""

        if keyword:
            refresh_books(search_book(keyword))
        else:
            refresh_books()

    tk.Button(
        search_frame,
        text="Search",
        command=perform_search,
        bg=ACCENT_COLOR,
        fg=TEXT_COLOR,
        relief="flat"
    ).pack(side="left", padx=5)

    tk.Button(
        search_frame,
        text="Show All",
        command=lambda: refresh_books(),
        bg=CARD_COLOR,
        fg=TEXT_COLOR,
        relief="flat"
    ).pack(side="left", padx=5)
        # Delete selected book
            # Load selected book details into the form
    def edit_selected_book():
        selected = tree.selection()

        if not selected:
            message.config(
                text="Please select a book to edit.",
                fg="#F87171"
            )
            return

        book = tree.item(selected[0], "values")

        selected_book_id[0] = book[0]

        entries["Title"].delete(0, tk.END)
        entries["Title"].insert(0, book[1])

        entries["Author"].delete(0, tk.END)
        entries["Author"].insert(0, book[2])

        entries["Category"].delete(0, tk.END)
        entries["Category"].insert(0, book[3])

        entries["Quantity"].delete(0, tk.END)
        entries["Quantity"].insert(0, book[4])

        message.config(
            text="Edit the details and click Save Book.",
            fg="#60A5FA"
        )

    def remove_selected_book():
        selected = tree.selection()

        if not selected:
            message.config(
                text="Please select a book first.",
                fg="#F87171"
            )
            return

        book = tree.item(selected[0], "values")
        book_id = book[0]

        # Confirmation dialog
        confirm = messagebox.askyesno(
            "Confirm Deletion",
            "Are you sure you want to delete this book?"
        )

        if not confirm:
            return

        try:
            delete_book(book_id)

            message.config(
                text="Book deleted successfully!",
                fg="#4ADE80"
            )

            refresh_books()

        except Exception as error:
            if "FOREIGN KEY constraint failed" in str(error):
                message.config(
                    text="Cannot delete this book because it has transaction history.",
                    fg="#F87171"
                )
            else:
                message.config(
                    text=f"Unable to delete book: {error}",
                    fg="#F87171"
                )      


    tk.Button(
        search_frame,
        text="Delete Selected", 
        command=remove_selected_book,
        bg="#DC2626",
        fg=TEXT_COLOR,
        relief="flat"
    ).pack(side="left", padx=5)
    tk.Button(
        search_frame,
        text="Edit Selected",
        command=edit_selected_book,
        bg="#D97706",
        fg=TEXT_COLOR,
        relief="flat"
    ).pack(side="left", padx=5)
    refresh_books()

   

def show_students():
    clear_page()

    # Page heading
    tk.Label(
        main_area,
        text="Student Management",
        font=("Arial", 25, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    ).pack(anchor="w", padx=35, pady=20)

    # Student form
    form = tk.Frame(main_area, bg=CARD_COLOR)
    form.pack(fill="x", padx=35, pady=10)

    tk.Label(
        form,
        text="Add New Student",
        font=("Arial", 16, "bold"),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    ).grid(row=0, column=0, columnspan=3, pady=12)

    fields = ["Name", "Department", "Phone"]
    entries = {}
    selected_student_id = [None]

    for i, field in enumerate(fields):
        tk.Label(
            form,
            text=field,
            bg=CARD_COLOR,
            fg=TEXT_COLOR
        ).grid(row=1, column=i, padx=10, pady=5)

        entry = tk.Entry(form, width=22)
        entry.grid(row=2, column=i, padx=10, pady=8)
        entries[field] = entry

    message = tk.Label(
        form,
        text="",
        bg=CARD_COLOR,
        fg="#4ADE80"
    )
    message.grid(row=4, column=0, columnspan=3, pady=5)

    # Student table
    columns = ("ID", "Name", "Department", "Phone")

    tree = ttk.Treeview(
        main_area,
        columns=columns,
        show="headings"
    )

    for column in columns:
        tree.heading(column, text=column)
        tree.column(column, width=160)

    # Refresh student list
    def refresh_students(data=None):
        for item in tree.get_children():
            tree.delete(item)

        students = view_students() if data is None else data

        for student in students:
            tree.insert("", "end", values=student)

    # Add or update student
    def save_student():
        name = entries["Name"].get().strip()
        department = entries["Department"].get().strip()
        phone = entries["Phone"].get().strip()

        if not name:
            message.config(
                text="Student name is required.",
                fg="#F87171"
            )
            return
        if phone and (not phone.isdigit() or len(phone) != 10):
            message.config(
                text="Phone number must contain exactly 10 digits.",
                fg="#F87171"
            )
            return
        try:
            if selected_student_id[0] is not None:
                update_student(
                    selected_student_id[0],
                    name,
                    department,
                    phone
                )
                selected_student_id[0] = None
                message.config(
                    text="Student updated successfully!",
                    fg="#4ADE80"
                )
            else:
                add_student(name, department, phone)
                message.config(
                    text="Student added successfully!",
                    fg="#4ADE80"
                )

            for entry in entries.values():
                entry.delete(0, tk.END)

            refresh_students()

        except Exception as error:
            message.config(
                text=f"Error: {error}",
                fg="#F87171"
            )

    # Search students
    def search_students():
        keyword = search_entry.get().strip()
        refresh_students(search_student(keyword))

    # Delete selected student
    def remove_selected_student():
        selected = tree.selection()

        if not selected:
            message.config(
                text="Please select a student first.",
                fg="#F87171"
            )
            return

        student = tree.item(selected[0], "values")
        student_id = student[0] 
        
        confirm = messagebox.askyesno(
            "Confirm Deletion",
            "Are you sure you want to delete this student?"
        )

        if not confirm:
            return
        try:
            delete_student(student_id)
            message.config(
                text="Student deleted successfully!",
                fg="#4ADE80"
            )
            refresh_students()

        except Exception as error:
            message.config(
                text=f"Cannot delete student: {error}",
                fg="#F87171"
            )

    # Edit selected student
    def edit_selected_student():
        selected = tree.selection()

        if not selected:
            message.config(
                text="Please select a student to edit.",
                fg="#F87171"
            )
            return

        student = tree.item(selected[0], "values")
        selected_student_id[0] = student[0]

        entries["Name"].delete(0, tk.END)
        entries["Name"].insert(0, student[1])

        entries["Department"].delete(0, tk.END)
        entries["Department"].insert(0, student[2])

        entries["Phone"].delete(0, tk.END)
        entries["Phone"].insert(0, student[3])

        message.config(
            text="Edit details and click Save Student.",
            fg="#60A5FA"
        )

    # Save button
    tk.Button(
        form,
        text="Save Student",
        command=save_student,
        bg=ACCENT_COLOR,
        fg=TEXT_COLOR,
        relief="flat",
        padx=20,
        pady=7
    ).grid(row=3, column=0, columnspan=3, pady=10)

    # Search section
    search_frame = tk.Frame(main_area, bg=BG_COLOR)
    search_frame.pack(fill="x", padx=35, pady=10)

    search_entry = tk.Entry(search_frame, width=30)
    search_entry.pack(side="left", padx=5)

    tk.Button(
        search_frame,
        text="Search",
        command=search_students,
        bg=ACCENT_COLOR,
        fg=TEXT_COLOR,
        relief="flat"
    ).pack(side="left", padx=5)

    tk.Button(
        search_frame,
        text="Show All",
        command=refresh_students,
        bg=CARD_COLOR,
        fg=TEXT_COLOR,
        relief="flat"
    ).pack(side="left", padx=5)

    tk.Button(
        search_frame,
        text="Edit Selected",
        command=edit_selected_student,
        bg="#D97706",
        fg=TEXT_COLOR,
        relief="flat"
    ).pack(side="left", padx=5)

    tk.Button(
        search_frame,
        text="Delete Selected",
        command=remove_selected_student,
        bg="#DC2626",
        fg=TEXT_COLOR,
        relief="flat"
    ).pack(side="left", padx=5)

    tree.pack(fill="both", expand=True, padx=35, pady=15)

    refresh_students()

def show_issue_return():
    clear_page()

    tk.Label(
        main_area,
        text="Issue / Return Books",
        font=("Arial", 25, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    ).pack(anchor="w", padx=35, pady=20)

    # Issue book form
    issue_frame = tk.Frame(main_area, bg=CARD_COLOR)
    issue_frame.pack(fill="x", padx=35, pady=15)

    tk.Label(
        issue_frame,
        text="Issue a Book",
        font=("Arial", 16, "bold"),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    ).grid(row=0, column=0, columnspan=2, pady=12)
    tk.Label(
        issue_frame,
        text="Enter the Book ID and Student ID from their respective tables.",
        font=("Arial", 10),
        bg=CARD_COLOR,
        fg="#AAB4C5"
    ).grid(row=0, column=2, columnspan=2, padx=10)
    tk.Label(
        issue_frame,
        text="Book ID",
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    ).grid(row=1, column=0, padx=15, pady=8)

    book_id_entry = tk.Entry(issue_frame, width=25)
    book_id_entry.grid(row=1, column=1, padx=15, pady=8)

    tk.Label(
        issue_frame,
        text="Student ID",
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    ).grid(row=2, column=0, padx=15, pady=8)

    student_id_entry = tk.Entry(issue_frame, width=25)
    student_id_entry.grid(row=2, column=1, padx=15, pady=8)

    message = tk.Label(
        issue_frame,
        text="",
        bg=CARD_COLOR,
        fg="#4ADE80"
    )
    message.grid(row=4, column=0, columnspan=2, pady=8)

    # Issue operation
    def issue_selected_book():
        book_id = book_id_entry.get().strip()
        student_id = student_id_entry.get().strip()

        if not book_id or not student_id:
            message.config(
                text="Please enter both Book ID and Student ID.",
                fg="#F87171"
            )
            return

        try:
            book_id = int(book_id)
            student_id = int(student_id)

            if book_id <= 0 or student_id <= 0:
                raise ValueError

            result = issue_book(book_id, student_id)

            if result:
                message.config(
                    text="Book issued successfully!",
                    fg="#4ADE80"
                )
                book_id_entry.delete(0, tk.END)
                student_id_entry.delete(0, tk.END)
                refresh_issue_table()
            else:
                message.config(
                    text="Unable to issue book. Check the IDs and availability.",
                    fg="#F87171"
                )

        except ValueError:
            message.config(
                text="Book ID and Student ID must be positive numbers.",
                fg="#F87171"
            )

    tk.Button(
        issue_frame,
        text="Issue Book",
        command=issue_selected_book,
        bg=ACCENT_COLOR,
        fg=TEXT_COLOR,
        relief="flat",
        padx=20,
        pady=7
    ).grid(row=3, column=0, columnspan=2, pady=10)

    # Transaction table
    columns = (
        "Transaction ID",
        "Book",
        "Student",
        "Issue Date",
        "Return Date",
        "Status"
    )

    tree = ttk.Treeview(
        main_area,
        columns=columns,
        show="headings"
    )

    for column in columns:
        tree.heading(column, text=column)
        tree.column(column, width=135)

    tree.pack(fill="both", expand=True, padx=35, pady=15)

   
       # Refresh transaction table
    def refresh_issue_table():
        for item in tree.get_children():
            tree.delete(item)

        for record in view_transactions():
            tree.insert("", "end", values=record)

    # Return selected book
    def return_selected_book():
        selected = tree.selection()

        if not selected:
            message.config(
                text="Please select a transaction first.",
                fg="#F87171"
            )
            return

        transaction = tree.item(selected[0], "values")
        transaction_id = int(transaction[0])
        confirm = messagebox.askyesno(
            "Confirm Return",
            "Are you sure you want to return this book?"
        )

        if not confirm:
            return
        result = return_book(transaction_id)

        if result:
            message.config(
                text="Book returned successfully!",
                fg="#4ADE80"
            )
            refresh_issue_table()
        else:
            message.config(
                text="Unable to return book. Check transaction status.",
                fg="#F87171"
            )

    # Return button
    tk.Button(
        main_area,
        text="Return Selected Book",
        command=return_selected_book,
        bg="#D97706",
        fg=TEXT_COLOR,
        relief="flat",
        padx=20,
        pady=8
    ).pack(anchor="e", padx=35, pady=5)

    # Load transaction records
    refresh_issue_table()

# Placeholder pages for upcoming features
def show_transactions():
    clear_page()

    status_filter = tk.StringVar(value="All")

    tk.Label(
        main_area,
        text="Transaction History",
        font=("Arial", 25, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    ).pack(anchor="w", padx=35, pady=20)

    # Filter and search frame
    filter_frame = tk.Frame(main_area, bg=BG_COLOR)
    filter_frame.pack(anchor="w", padx=35, pady=10)

    tk.Label(
        filter_frame,
        text="Filter:",
        bg=BG_COLOR,
        fg=TEXT_COLOR
    ).pack(side="left", padx=5)

    search_entry = tk.Entry(filter_frame, width=30)
    search_entry.pack(side="left", padx=15)

    # Table columns
    columns = (
        "Transaction ID",
        "Book",
        "Student",
        "Issue Date",
        "Return Date",
        "Status"
    )

    tree = ttk.Treeview(
        main_area,
        columns=columns,
        show="headings"
    )

    for column in columns:
        tree.heading(column, text=column)
        tree.column(column, width=140, anchor="center")

    tree.pack(fill="both", expand=True, padx=35, pady=15)

    # Load and filter transactions
    def load_transactions():
        for item in tree.get_children():
            tree.delete(item)

        selected_status = status_filter.get()
        keyword = search_entry.get().strip().lower()

        records = view_transactions()

        for record in records:
            status_match = (
                selected_status == "All"
                or record[5] == selected_status
            )

            search_match = any(
                keyword in str(value).lower()
                for value in record
                if value is not None
            )

            if status_match and search_match:
                tree.insert("", "end", values=record)

    # Filter buttons
    for status in ("All", "Issued", "Returned"):
        tk.Button(
            filter_frame,
            text=status,
            command=lambda s=status: (
                status_filter.set(s),
                load_transactions()
            ),
            bg=ACCENT_COLOR,
            fg=TEXT_COLOR,
            relief="flat",
            padx=15,
            pady=5
        ).pack(side="left", padx=5)

    # Search button
    tk.Button(
        filter_frame,
        text="Search",
        command=load_transactions,
        bg=ACCENT_COLOR,
        fg=TEXT_COLOR,
        relief="flat",
        padx=15,
        pady=5
    ).pack(side="left", padx=5)

    load_transactions()

# Sidebar
sidebar = tk.Frame(
    root,
    bg=SIDEBAR_COLOR,
    width=230
)

sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

# Application title
tk.Label(
    sidebar,
    text="📚 LIBRARY SYSTEM",
    font=("Arial", 17, "bold"),
    bg=SIDEBAR_COLOR,
    fg=TEXT_COLOR
).pack(pady=30)


# Navigation function
def create_sidebar_button(text, command):
    button = tk.Button(
        sidebar,
        text=text,
        font=("Arial", 12),
        bg=SIDEBAR_COLOR,
        fg=TEXT_COLOR,
        activebackground=ACCENT_COLOR,
        activeforeground=TEXT_COLOR,
        relief="flat",
        anchor="w",
        padx=25,
        pady=12,
        cursor="hand2",
        command=command
    )

    button.pack(fill="x", padx=10, pady=4)


# Sidebar navigation buttons
create_sidebar_button("🏠  Dashboard", show_dashboard)
create_sidebar_button("📖  Books", show_books)
create_sidebar_button("👨‍🎓  Students", show_students)
create_sidebar_button("🔄  Issue / Return", show_issue_return)
create_sidebar_button(
    "📋  Transactions",
    show_transactions
)

# Open dashboard when application starts
show_dashboard()
