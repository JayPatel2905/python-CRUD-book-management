from connection import connect


def issue():
    conn = connect()
    cursor = conn.cursor()
    book_id = input("Enter book id you want to issue: ")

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
            "UPDATE books SET status = 'issued' WHERE book_id = %s",
            (book_id,)
        )
        conn.commit()
        print("Book issued successfully \n")
    else:
        print("Book already issued \n")

    cursor.close()
    conn.close()
