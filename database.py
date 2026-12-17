import psycopg2

db = psycopg2.connect(
    database="dnd",
    user="lesha222",
    password=input("Пароль:78768 "),
    host="127.0.0.1",
    port="5432"
)

cur = db.cursor()
cur.execute("SELECT * FROM dnd")

print(cur.fetchall())

cur.close()
db.close()
