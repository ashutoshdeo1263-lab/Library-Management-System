
from database import connect_db


def add_book(title, author, category, quantity):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO books (title, author, category, quantity)
        VALUES (?, ?, ?, ?)
    """, (title, author, category, quantity))

    conn.commit()
    conn.close()

    print("Book added successfully!")

def view_books():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    conn.close()

    return books

def search_book(keyword):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM books
        WHERE title LIKE ? OR author LIKE ?
    """, (f"%{keyword}%", f"%{keyword}%"))

    books = cursor.fetchall()

    conn.close()

    return books

def delete_book(book_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM books WHERE book_id = ?",
        (book_id,)
    )

    conn.commit()
    conn.close()

def update_book(book_id, title, author, category, quantity):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE books
        SET title = ?, author = ?, category = ?, quantity = ?
        WHERE book_id = ?
    """, (title, author, category, quantity, book_id))

    conn.commit()
    conn.close()
def delete_book(book_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM books WHERE book_id = ?",
        (book_id,)
    )

    conn.commit()
    conn.close()
def update_book(book_id, title, author, category, quantity):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE books
        SET title = ?, author = ?, category = ?, quantity = ?
        WHERE book_id = ?
    """, (title, author, category, quantity, book_id))

    conn.commit()
    conn.close()