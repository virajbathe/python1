import sqlite3

conn=sqlite3.connect('students.db')
cursor=conn.cursor()
#table
cursor.execute('''
        create table if not exists students(
            sid integer primary key,
            sname text not null,
            sage integer null
            )
            ''')   
print("created!")