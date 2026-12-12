import sqlite3

def create_database():

    connection = sqlite3.connect("agripredict.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS crop_prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            crop TEXT NOT NULL,
            market TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)

    cursor.execute("""
        SELECT COUNT(*) FROM crop_prices
    """)

    if cursor.fetchone()[0] == 0:

        sample_data = [
            ("Tomato", "Hubballi", 2200),
            ("Onion", "Hubballi", 1800),
            ("Potato", "Hubballi", 1500),
            ("Tomato", "Bengaluru", 2500),
            ("Onion", "Bengaluru", 2000)
        ]

        cursor.executemany("""
            INSERT INTO crop_prices
            (crop, market, price)
            VALUES (?, ?, ?)
        """, sample_data)

    connection.commit()
    connection.close()

    print("AgriPredict database created successfully!")

if __name__ == "__main__":
    create_database()