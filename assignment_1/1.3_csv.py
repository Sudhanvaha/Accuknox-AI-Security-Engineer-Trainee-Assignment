import pandas as pd
import sqlite3

df=pd.read_csv("users.csv")


conn=sqlite3.connect("users.db")
cursor=conn.cursor()

cursor.execute(
    """ 
    create table if not exists users(
    id integer primary key autoincrement,
    name text,
    email text unique,
    age integer
    )

"""
)

for index,user in df.iterrows():
    cursor.execute(
        """ 
        insert into users (name,email,age)
        values (?,?,?)
    """,(user["name"],user["email"],int(user["age"]))
    )

try:
    conn.commit()

    cursor.execute(
        "select * from users"
    )
    print(cursor.fetchall())
except sqlite3.Error as e:
    print("Database error:", e)
finally:
    conn.close()