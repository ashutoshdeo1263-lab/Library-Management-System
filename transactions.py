
from database import connect_db
from datetime import date


# Issue a book to a student
def issue_book(book_id, student_id):

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("BEGIN IMMEDIATE")

    try:
        # Check book availability
        cursor.execute(
            "SELECT quantity FROM books WHERE book_id = ?",
            (book_id,)
        )
        book = cursor.fetchone()

        if book is None:
            print("Book not found!")
            return False

        if book[0] <= 0:
            print("Book is not available!")
            return False

        # Check student
        cursor.execute(
            "SELECT student_id FROM students WHERE student_id = ?",
            (student_id,)
        )

        if cursor.fetchone() is None:
            print("Student not found!")
            return False

        # Create transaction
        issue_date = date.today().isoformat()

        cursor.execute("""
            INSERT INTO transactions
            (book_id, student_id, issue_date, status)
            VALUES (?, ?, ?, 'Issued')
        """, (book_id, student_id, issue_date))

        # Reduce available quantity
        cursor.execute("""
            UPDATE books
            SET quantity = quantity - 1
            WHERE book_id = ? AND quantity > 0
        """, (book_id,))

        if cursor.rowcount == 0:
            raise Exception("Book availability changed!")

        conn.commit()
        print("Book issued successfully!")
        return True

    except Exception as e:
        conn.rollback()
        print("Error:", e)
        return False

    finally:
        conn.close()

# Return an issued book
def return_book(transaction_id):

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("BEGIN IMMEDIATE")

    try:
        cursor.execute("""
            SELECT book_id, status
            FROM transactions
            WHERE transaction_id = ?
        """, (transaction_id,))

        transaction = cursor.fetchone()

        if transaction is None:
            print("Transaction not found!")
            return False

        book_id, status = transaction

        if status != "Issued":
            print("This book has already been returned!")
            return False

        return_date = date.today().isoformat()

        cursor.execute("""
            UPDATE transactions
            SET status = 'Returned', return_date = ?
            WHERE transaction_id = ? AND status = 'Issued'
        """, (return_date, transaction_id))

        if cursor.rowcount == 0:
            print("Return operation failed!")
            return False

        cursor.execute("""
            UPDATE books
            SET quantity = quantity + 1
            WHERE book_id = ?
        """, (book_id,))

        conn.commit()
        print("Book returned successfully!")
        return True

    except Exception as e:
        conn.rollback()
        print("Error:", e)
        return False

    finally:
        conn.close()

# View transaction history
def view_transactions():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            t.transaction_id,
            b.title,
            s.name,
            t.issue_date,
            t.return_date,
            t.status
        FROM transactions t
        JOIN books b ON t.book_id = b.book_id
        JOIN students s ON t.student_id = s.student_id
        ORDER BY t.transaction_id DESC
    """)

    records = cursor.fetchall()

    conn.close()
    return records
