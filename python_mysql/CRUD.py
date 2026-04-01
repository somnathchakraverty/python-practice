import mysql.connector

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="root",
        database="workflow"
    )

    cursor = db.cursor()
    print("Connection successful")

    insert_query = """
    INSERT INTO users 
    (username, email, full_name, status, created_at, updated_at)
    VALUES (%s, %s, %s, %s, NOW(), NOW())
    """

    values = ("helll", "heo@gmail.com", "hello joe", "active")

    cursor.execute(insert_query, values)

    db.commit()

    inserted_id = cursor.lastrowid

    print("Data inserted successfully")
    print("Inserted ID:", inserted_id)

except Exception as e:
    print("Error occurred:")
    print(e)

finally:
    if 'cursor' in locals():
        cursor.close()
    if 'db' in locals() and db.is_connected():
        db.close()