import mysql.connector

class Database:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="sql123",   
            database="personal_tracker_db"
        )
        self.cursor = self.conn.cursor()

    def execute(self, query, params=None, fetch=False):
        self.cursor.execute(query, params or ())
        if fetch:
            result = self.cursor.fetchall()
            return result
        else:
            self.conn.commit()
    