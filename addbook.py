from connection import connect


query="insert into books(book_name,author_name,book_id,status) values(%s,%s,%s,%s)"


def add_book():
    conn=connect()
    cursor=conn.cursor()
    status="available"
    book_name=input("enter books name- ")
    author_name=input("enter authors name- ")
    book_id=input("enter book id- ")
    cursor.execute(query,(book_name,author_name,book_id,status,))
    print("book sucessfully added \n")

    conn.commit()
    conn.close()