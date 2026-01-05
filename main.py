import json, sqlite3

conn = sqlite3.connect('company.db')
cur = conn.cursor()

cur.executescript ('''
DROP TABLE IF EXISTS Employee;
DROP TABLE IF EXISTS Projects;

CREATE TABLE Employee (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    name TEXT,
    email TEXT, 
    department TEXT,
    role TEXT,
    active INTEGER
);

CREATE TABLE Projects (
    project_id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,   
    status TEXT
);            
''')
            
file_name = r"C:\Users\CHRISTIAN\Documents\GIT_GITHUB\python_sql_data_company\company_data.json"
with open(file_name, 'r', encoding='utf-8') as file:
    data = json.load(file)

    for emp in data['employees']:
        cur.execute('''INSERT or IGNORE INTO Employee
                    (id, name, email, department, role, active)
                    VALUES (?, ?, ?, ?, ?, ?)''',(
                        emp['id'],
                        emp['name'],
                        emp['email'],
                        emp['department'],
                        emp['role'],
                        emp['active']
                    )
        )
    for pro in data['projects']:
        cur.execute('''INSERT or IGNORE INTO Projects
                    (project_id, name, department, status)
                    VALUES (?, ?, ?, ?)''',(
                        pro['project_id'],
                        pro['name'],
                        pro['department'],
                        pro['status']
                    )
        )
    conn.commit()
    print("Active employees:")
    for row in cur.execute('SELECT name, role FROM Employee WHERE active = 1 '):
        print(row)
conn.close()