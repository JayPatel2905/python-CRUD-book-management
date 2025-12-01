from connection import connect


def delete_book():
    conn = connect()
    cursor = conn.cursor()
    book_id = input("Enter book id you want to delete: ")

    cursor.execute(
        "SELECT status FROM books WHERE book_id = %s",
        (book_id,)
    )
    result = cursor.fetchone()

    if result is None:
        print("Book not found \n")
        return

    status = result[0]

    if status == "available":
        cursor.execute(
            "DELETE from books WHERE book_id = %s", (book_id,)
        )
        conn.commit()
        print("Book deleted successfully \n")
    else:
        print("Book is issued \n")

    cursor.close()
    conn.close()