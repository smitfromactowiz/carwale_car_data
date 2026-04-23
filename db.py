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
CREATE TABLE IF NOT EXISTS cars4 (
    id INT AUTO_INCREMENT PRIMARY KEY,
    brandname VARCHAR(255),    
    carname VARCHAR(255),
    carlink TEXT,
    varientdata JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""
mycursor.execute(query)


def insert_car_data(data):
    mycursor = mydb.cursor()
    
    query = """
    INSERT INTO cars4 (
        brandname,
        carname,
        carlink,
        varientdata
    ) VALUES (%s, %s,%s,%s)
    """

    values = (
        data.get("brandname"),
        data.get("carname"),
        data.get("carlink"),
        json.dumps(data.get("varientdata"))
    )

    mycursor.execute(query, values)
    mydb.commit()
    print("Data inserted successfully") 

def fetch_all_cars():
    mycursor = mydb.cursor(dictionary=True)  # get result as dict
    
    query = "SELECT * FROM cars"
    mycursor.execute(query)
    
    result = mycursor.fetchall()
    return result