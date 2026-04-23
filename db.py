import mysql.connector
import json

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="actowiz",
    database="carwala"
)

mycursor = mydb.cursor()

query = """
CREATE TABLE IF NOT EXISTS cars1 (
    id INT AUTO_INCREMENT PRIMARY KEY,
    
    carname VARCHAR(255),
    carlink TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""
mycursor.execute(query)


def insert_car_data(data):
    mycursor = mydb.cursor()
    
    query = """
    INSERT INTO cars1 (
        carname,
        carlink
    ) VALUES (%s, %s)
    """

    values = (
        data.get("carname"),
        data.get("carlink")
    )

    mycursor.execute(query, values)
    mydb.commit()
    print("Data inserted successfully") 