""" my_name=Abinaya K
I used a open libraryAPI cause that is free,no need API.
I took just 5books for testing thats enough """

import requests 
import csv 
#this is open library link
url="https://openlibrary.org/search.json?q=python&limit=5"
response=requests.get(url)
#received data convert to JSON
data=response.json()

books=data["docs"]
#create anew file books.csv
with open("books.csv","w",newline="",encoding="utf-8") as file:
    writer=csv.writer(file)
    #look at all book one by one
    for book in books:
        title=book.get("title","don't know")
        author_list=book.get("author_name",["don't know"])
        author=author_list[0]
        year=book.get("first_publish_year",0)
        #just we write 3things in file
        writer.writerow([title,author,year])
print("yes! complete look books.csv file")    
