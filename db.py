import os

import psycopg2


class Database:
    def __init__(self):
        self.connection = psycopg2.connect(
            host=os.environ.get("DB_HOST"),
            port=os.environ.get("DB_PORT"),
            database=os.environ.get("DB_NAME"),
            user=os.environ.get("DB_USER"),
            password=os.environ.get("DB_PASSWORD"),
        )

    def create_task(self, task):
        cursor = self.connection.cursor()
        cursor.execute(
            "INSERT INTO tasks (title, description) VALUES (%s, %s)",
            (task.title, task.description),
        )
        self.connection.commit()
        cursor.close()
        
    def validate_user(self, username: str, password: str) -> bool:
        cursor = self.connection.cursor()
        try:
            cursor.execute("CALL ValidateUser(%s::VARCHAR, %s::VARCHAR)", (username, password))
        except Exception as e:
            self.connection.rollback()  # Roll back the transaction
            print(f"Error occurred: {e}")
            raise  # Re-raise the exception if needed
        user_exists = cursor.fetchone()[0]  # Fetch the OUT parameter result
        cursor.close()
        return user_exists