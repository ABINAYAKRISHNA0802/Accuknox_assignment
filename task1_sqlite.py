import requests
import sqlite3

# 1.ask data from api
url="https://openlibrary.org/search.json?q=python&limit=5"
response=requests.get(url)
data=response.json()
books=data["docs"]
# 2.open the db-then it shows the books.db
conn=sqlite3.connect("books.db") 
cursor=conn.cursor()
# 3.create a table
cursor.execute("""
CREATE TABLE IF NOT EXISTS books(
    title TEXT,
    author TEXT,
    year INTEGER
)
""")
#store the book one by one
for book in books:
    title=book.get("title","don't know")
    author_list=book.get("author_name",["don,t know"])
    author=author_list[0]
    year=book.get("first_published_year",0)
    cursor.execute("INSERT INTO books VALUES (?,?,?)",(title,author,year))
#save
conn.commit()
#it shows correctly save
print(("--Database la irukkur books--"))
cursor.execute("SELECT *FROM books")
for row in cursor.fetchall():
    print(row)
#close db
conn.close()
print("yes!complete, look at the books.db")   