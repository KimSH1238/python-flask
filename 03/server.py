# 4. 라우팅 항에 대한 모방코딩
from flask import Flask
import random
app=Flask(__name__)

@app.route('/')
def index():
    return 'Welcome'

@app.route('/create/')
def create():
    return 'Create'

@app.route('/read/<id>/')
def read(id):
    print(id)
    return 'Read 1'
app.run(port=5001)