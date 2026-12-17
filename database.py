import psycopg2

connection = psycopg2.connect(
    database="dnd",
    user="lesha111",
    password="111",
    host="localhost",
    port="5432"
)

cursor = connection.cursor()
cursor.execute("SELECT * FROM dnd")

for character in cursor.fetchall():
    print(character)

cursor.close()
connection.close()
