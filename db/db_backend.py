# -*- coding: utf-8 -*-
from bottle import Bottle, request
import os
import shutil
import sqlite3
import json

with open("/etc/DABASEPATH.ini") as f:
    db_folder = f.read()

db_file = 'app_database.db'

if not os.path.isfile(f'{db_folder}/{db_file}'):
     os.makedirs(db_folder, exist_ok=True)
     shutil.copy(db_file, f'{db_folder}/{db_file}')
     

# Connecting to sqlite
conn = sqlite3.connect(f'{db_folder}/{db_file}')

# Creating a cursor object using 
# the cursor() method
cursor = conn.cursor()

app = Bottle()

serverAddres = "0.0.0.0"
serverPort = 3306

@app.route('/read', method='GET')
def read():
    resourceID = request.query.resourceID or -1
    if resourceID == -1:
        sql_txt = f'''SELECT * FROM text_tbl'''
        cursor.execute(sql_txt)
        output = cursor.fetchall()
    else:
        sql_txt = f'''SELECT * FROM text_tbl where id = {resourceID}'''
        cursor.execute(sql_txt)
        output = cursor.fetchone()
    return json.dumps(output)

@app.route('/create', method='POST')
def create():
    sql_txt = f'''INSERT INTO text_tbl(PAGE_TEXT) VALUES ("{request.forms.get("text_content")}")'''
    cursor.execute(sql_txt)
    conn.commit()
    return #return 'OK'

@app.route('/update', method='PUT')
def update():
    sql_txt = f'''UPDATE text_tbl SET PAGE_TEXT = "{request.forms.get("text_content")}" WHERE id = {request.forms.get("id")}'''
    cursor.execute(sql_txt)
    conn.commit()
    return #return 'OK'

@app.route('/delete', method="DELETE")
def delete():
    resourceID = request.forms.get("id") or -1
    if resourceID == -1:
        sql_txt = f'''DELETE * FROM text_tbl'''
    else:
        sql_txt = f'''DELETE FROM text_tbl where id = {resourceID}'''
    cursor.execute(sql_txt)
    conn.commit()
    return #return 'OK'

def main():
    app.run(host = serverAddres, port = serverPort, debug=True)

if __name__ == '__main__':
    main()
    
