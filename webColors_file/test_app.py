# -*- coding: utf-8 -*-
from bottle import Bottle, template, static_file
import os

app = Bottle()
serverAddres = '0.0.0.0'
serverPort = 80
BODY_COLOR = "red"

@app.route('/favicon.ico')
def favicon():
     return static_file('favicon.png', root='./static')

@app.route('/')
def index():
  return template('index', BODY_COLOR = BODY_COLOR)

def main():
  print(__file__)
  print(f"Starting test app version: {BODY_COLOR}")

  app.run(host = serverAddres, port = serverPort, debug=True)

if __name__ == '__main__':
  try:
     with open("/etc/web-colors/COLOR") as f:
       BODY_COLOR = f.read()
  except:
     pass
  main()
    
