# -*- coding: utf-8 -*-
from bottle import Bottle, request as bottle_request, template, static_file\
                , redirect
import requests
import json
import os

app = Bottle()
serverAddres = "0.0.0.0"
serverPort = 80


DB_SERVER = os.environ['DB_SERVER']
DB_PORT = os.environ['DB_PORT']
base_url = f'http://{DB_SERVER}:{DB_PORT}'

    
@app.route('/static/<filepath:path>')
def static_content(filepath):
    return static_file(filepath, root='./static')

@app.route('/')
def index():
    endpoint = '/read'
    names = json.loads(processQuery(endpoint))
    return template('index', items = names)

@app.route('/add')
def add():
    return template('edit')
    
@app.route('/edit')
def edit():
    text_id = bottle_request.query.textID
    endpoint = f'/read?resourceID={text_id}'
    names = json.loads(processQuery(endpoint))
    return template('edit', name = names[1], txt_id = names[0])

@app.route('/save', method="POST")
def save():
    name = bottle_request.forms.get("name") or -1
    if name == -1:
        redirect('/add')
    else:
        endpoint = '/create'
        payload = {'text_content': name}
        return processQuery(endpoint, payload, 'POST')

@app.route('/update', method="POST")
def replace():
    name = bottle_request.forms.get("name") or -1
    if name == -1:
        redirect('/add')
    else:
        endpoint = '/update'
        payload = {'text_content': name,
                   'id': bottle_request.forms.get("txt_id")}
        return processQuery(endpoint, payload, 'PUT')

@app.route('/delete', method="DELETE")
def delete():
    endpoint = '/delete'
    payload = {'id': bottle_request.query.textID}
    return processQuery(endpoint, payload, 'DELETE')

def processQuery(endPoint, payload = None, method = 'GET'):
    url =  base_url + endPoint
    if method == 'PUT':
        response = requests.put(url, data = payload)
    elif method == 'POST':
        response = requests.post(url, data = payload)
    elif method == 'DELETE':
        response = requests.delete(url, data = payload)
        return response.text
    else:
        response = requests.get(url)
        return response.text
    if response.status_code != 200:
       return response.text
    else:
       redirect('/')

def main():
    app.run(host = serverAddres, port = serverPort, debug=True)

if __name__ == '__main__':
    main()
    
