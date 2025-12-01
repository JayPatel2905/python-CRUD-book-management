from connection import connect


def return_book():
    conn = connect()
    cursor = conn.cursor()


    book_id = input("Enter book id you want to return: ")
    cursor.execute("update books set status='available' where book_id=%s",(book_id,))
    print("book successfully returned \n")

    
    cursor.close()
    conn.commit()