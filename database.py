import sqlite3
import os

DB_PATH = "./data/shoppinglist.db"

def exist_db():

    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()


    cursor.execute('''
        CREATE TABLE IF NOT EXISTS lists (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            list_number INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                list_id INTEGER NOT NULL,
                name TEXT NOT NULL,
                FOREIGN KEY (list_id) references lists(id)
        )
    ''')

    conn.commit()

    conn.close()

def seed_db():  # <-- gleiche Ebene wie exist_db!
    exist_db()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    for list_number in range(1, 4):
        cursor.execute("INSERT INTO lists (list_number) VALUES (?)", (list_number,))
        list_id = cursor.lastrowid
        items = [
            ("Milch",), ("Brot",), ("Eier",)
        ] if list_number == 1 else [
            ("Butter",), ("Käse",)
        ] if list_number == 2 else [
            ("Apfel",), ("Banane",), ("Orange",), ("Trauben",)
        ]
        cursor.executemany(
            "INSERT INTO items (list_id, name) VALUES (?, ?)",
            [(list_id, name) for (name,) in items]
        )
    conn.commit()
    conn.close()
    print("Testdaten eingefügt!")



def create_list():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('''
        SELECT MAX(list_number) FROM lists
    ''')

    result = cursor.fetchone()[0]

    next_number = 1 if result is None else result + 1
    cursor.execute("INSERT INTO lists (list_number) VALUES (?)", (next_number,))

    new_list_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return new_list_id, next_number

def get_items_by_list(list_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()


    cursor.execute("SELECT * FROM items WHERE list_id = ?", (list_id,))
    items = cursor.fetchall()

    conn.close()
    return items

def get_all_items():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM items")
    items = cursor.fetchall()
    conn.close()
    return items

def add_item():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    list_id = cursor.execute("SELECT MAX(list_number) FROM lists").fetchone()[0]
    cursor.execute("INSERT INTO items (list_id, name) VALUES (?, ?)", (1, list.html))

if __name__ == "__main__":
    seed_db()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('''SELECT * FROM lists''')
    print("Listen: ", cursor.fetchall())

    cursor.execute('''SELECT * FROM items''')
    print("Items: ", cursor.fetchall())

    conn.close()

