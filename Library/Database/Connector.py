import mysql.connector
class Database:
    def connnect(self):
        connection = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "khushi",
            database = "sunday"
        )
        return connection