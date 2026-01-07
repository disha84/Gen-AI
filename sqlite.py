import sqlite3

## Connectt to SQlite
connection=sqlite3.connect("student1.db")

# Create a cursor object to insert record,create table

cursor=connection.cursor()

## create the table
table_info="""
Create table STUDENT1(NAME VARCHAR(25),CLASS VARCHAR(25),
SECTION VARCHAR(25),MARKS INT);

"""
cursor.execute("CREATE TABLE IF NOT EXISTS STUDENT1(id INTEGER PRIMARY KEY, name TEXT, age INTEGER, city TEXT)")


## Insert Some more records

cursor.execute('''Insert Into STUDENT1 values('Jalpa','Data Science','A',90)''')
cursor.execute('''Insert Into STUDENT1 values('Parth','Data Science','B',100)''')
cursor.execute('''Insert Into STUDENT1 values('Vivek','Data Science','A',86)''')
cursor.execute('''Insert Into STUDENT1 values('Vikash','DEVOPS','A',50)''')
cursor.execute('''Insert Into STUDENT1 values('Dipali','DEVOPS','A',35)''')

## Disspaly ALl the records

print("The isnerted records are")
data=cursor.execute('''Select * from STUDENT1''')
for row in data:
    print(row)

## Commit your changes int he databse
connection.commit()
connection.close()
