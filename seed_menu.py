import sqlite3

conn = sqlite3.connect("restaurant.db")
cursor = conn.cursor()

cursor.execute("DELETE FROM menu")

menu_items = [
    ("Burger", 8.99),
    ("Popcorn", 2.99),
    ("Pretzel", 3.99),
    ("HotDog", 1.99),
    ("Pizza", 7.99),
    ("Icee", 1.99),
    ("Soda", 1.99),
]

cursor.executemany("INSERT INTO menu (item_name, price) VALUES (?, ?)", menu_items)

conn.commit()
conn.close()

print("Menu items added!")