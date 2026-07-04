import sqlite3

DB_NAME = "cities.db"

conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

print("SQLite console. Type SQL queries.")
print("Example: SELECT * FROM cities;")
print("Type exit to quit.\n")

while True:
    query = input("sql> ").strip()

    if query.lower() in ("exit", "quit"):
        break

    if not query:
        continue

    try:
        cursor.execute(query)

        if query.lower().startswith("select"):
            rows = cursor.fetchall()

            for row in rows:
                print(row)

            print(f"{len(rows)} row(s)")
        else:
            conn.commit()
            print("Query executed.")

    except sqlite3.Error as error:
        print("SQL error:", error)

conn.close()