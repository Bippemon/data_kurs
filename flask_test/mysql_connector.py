import mysql.connector 

conn = mysql.connector.connect(
    host='mysql_db',
    user='root',
    password='example',
    database='mydb'
    )


cursor = conn.cursor()

cursor.execute("SELECT * FROM dogs")

result = cursor.fetchall()

print(result)

#for i in result:
#    print(i)
