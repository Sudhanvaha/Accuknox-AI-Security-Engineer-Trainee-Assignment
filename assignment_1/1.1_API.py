import requests
import sqlite3

conn=sqlite3.connect("book.db")
cursor=conn.cursor()


url="https://openlibrary.org/search.json"
params={
    "q":"*the*",
    "limit":10,
    "fields":"title,author_name,first_publish_year,id"
}

books=[]
try:
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()
    books = data.get("docs", [])

except requests.exceptions.RequestException as e:
    print("API request failed:", e)

except ValueError:
    print("Invalid JSON response")



cursor.execute("""
create table if not exists books(
id text primary key,
title text,
author_name text,
first_publish_year int
)"""
               )


for book in books:
    cursor.execute("""
        INSERT OR IGNORE INTO books
        (id, title, author_name, first_publish_year)
        VALUES (?, ?, ?, ?)
    """, (
        book.get("id"),
        book.get("title"),
        ", ".join(book.get("author_name", [])),
        book.get("first_publish_year")
    ))
conn.commit()


cursor.execute("SELECT * FROM books")

rows = cursor.fetchall()

for row in rows:
    print(row)
