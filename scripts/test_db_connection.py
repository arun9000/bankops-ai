from backend.app.db.connection import get_db_connection

connection = get_db_connection()

print("Database connection successful!")

cursor = connection.cursor()
cursor.execute("SELECT version();")

result = cursor.fetchone()

print("PostgreSQL version:")
print(result[0])

cursor.close()
connection.close()