from connection import connect
def test_connection():
    conn=connect()
    assert conn.is_connected()
    conn.close()