import sqlite3

def connect():
    return sqlite3.connect("restaurant.db")

def show_menu():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM menu")
    items = cursor.fetchall()

    print("\n---MENU---")
    for item in items:
        print(f"{item[0]}, {item[1]} - ${item[2]}")

    conn.close()

def place_order():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM menu")
    items = cursor.fetchall()

    print("\n--- MENU ---")
    for item in items:
        print(f"{item[0]}. {item[1]} - ${item[2]}")

    item_id = input("\nEnter item ID: ")
    quantity = input("Enter quantity: ")

    cursor.execute(
        "SELECT item_name, price FROM menu WHERE item_id = ?",
        (item_id,)
    )

    item = cursor.fetchone()

    if item:
        total = item[1] * int(quantity)

        cursor.execute("""
            INSERT INTO orders (customer_name, item_name, quantity, total)
            VALUES (?, ?, ?, ?)
        """, ("Customer", item[0], quantity, total))

        conn.commit()


        print("DEBUG: Order inserted into database")
        print(f"Order placed: {quantity} x {item[0]} = ${total:.2f}")

    else:
        print("Invalid item ID")

    conn.close()

    
def view_orders():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM orders")
    orders = cursor.fetchall()

    print("\n--- ORDERS ---")

    if len(orders) == 0:
        print("No orders found.")
    else:
        for order in orders:
            print(f"""
Order ID: {order[0]}
Customer: {order[1]}
Item: {order[2]}
Quantity: {order[3]}
Total: ${order[4]}
""")

    conn.close()

def main():
        while True:
            print("\n=== RESTAURANT SYSTEM ===")
            print("1. View Menu")
            print("2. Place Order")
            print("3. View Orders")
            print("4. Exit")

            choice = input("Select an option: ")

            if choice == "1":
                show_menu()
            elif choice == "2":
                place_order()
            elif choice == "3":
                view_orders()
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Invalid option")


main()