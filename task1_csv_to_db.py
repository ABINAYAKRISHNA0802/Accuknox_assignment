import csv
import sqlite3
#create users.csv file 
with open("users.csv","w",newline="",encoding="utf-8") as file:
    writer=csv.writer(file)
    writer.writerow(["name","email"])
    writer.writerow(["Ram","ram@gmail.com"])
    writer.writerow(["Priya","priya@gmail.com"])
    writer.writerow(["Arun","arun@gmail.com"])
print("users.csv ready")
#open db
conn=sqlite3.connect("user.db")
cursor=conn.cursor()
#create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    name TEXT,
    email TEXT          
)
""")
#put data db from csv
with open("users.csv","r",encoding="utf-8") as file:
    reader=csv.reader(file)
    next(reader)
    for row in reader:
        cursor.execute("INSERT INTO users VALUES(?,?)",row)
#SAVE
conn.commit()
#for check
print("user from db")
cursor.execute("SELECT * FROM users")
for row in cursor.fetchall():
    print(row)
conn.close()
print("yes!complete,look at user.db")