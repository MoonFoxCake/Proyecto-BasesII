import os
import psycopg2

# TODO: Excepciones para elementos duplicados
# ! Error cuando una transaccion anterior fallo y se intenta ejecutar otra:
# ! psycopg2.errors.InFailedSqlTransaction: current transaction is aborted, commands ignored until end of transaction block

class Database:
    def __init__(self):
        self.connection = psycopg2.connect(
            host=os.environ.get("DB_HOST"),
            port=os.environ.get("DB_PORT"),
            database=os.environ.get("DB_NAME"),
            user=os.environ.get("DB_USER"),
            password=os.environ.get("DB_PASSWORD"),
        )

    def register_user(self, user):
        cursor = self.connection.cursor()
        cursor.execute(
            "CALL AddUser(%s, %s, %s, %s)",
            (user.name, user.mail, user.password, user.role),
        )
        self.connection.commit()
        cursor.close()

    def delete_user(self, user):
        cursor = self.connection.cursor()
        cursor.execute(
            "CALL DeleteUser(%s)",
            (user.UserID)  
        )
        self.connection.commit()
        cursor.close()

    def edit_user(self, user):
        cursor = self.connection.cursor()
        cursor.execute(
            "CALL EditUser(%s, %s, %s, %s, %s)",
            (user.UserID, user.name, user.mail, user.password, user.role)
        )
        self.connection.commit()
        cursor.close()

    def create_post(self, post):
        cursor = self.connection.cursor()
        cursor.execute(
            "CALL CreatePost(%s, %s, %s, %s, %s)",
            (post.AuthorID, post.Texto, post.MediaType, post.MediaURL, post.Caption)
        )
        self.connection.commit()
        cursor.close()