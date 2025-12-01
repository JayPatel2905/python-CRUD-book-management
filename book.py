from connection import connect



def all_books():
    conn=connect()
    cursor=conn.cursor()
    cursor.execute("select * from books")
    all_book=cursor.fetchall()
    for book in all_book:
        print(book,"\n")
    cursor.close()
    conn.commit()

def available_books():
    conn=connect()
    cursor=conn.cursor()
    cursor.execute("select * from books where status='available'")
    available_book=cursor.fetchall()
    for book in available_book:
        print(book,"\n")
    cursor.close()
    conn.commit()

def unavailable_books():
    conn=connect()
    cursor=conn.cursor()
    cursor.execute("select * from books where status='issued'")
    unavailable_books=cursor.fetchall()
    for book in unavailable_books:
        print(book,"\n")


    cursor.close()
    conn.commit()