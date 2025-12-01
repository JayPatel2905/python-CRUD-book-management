import os
import mysql.connector
from dotenv import load_dotenv
load_dotenv()


def connect():
    return mysql.connector.connect(
        host=os.getenv("host"),
        user=os.getenv("user"),
        password=os.getenv("password"),
        database= os.getenv("database"))
