from flask import Flask
import random
app=Flask(__name__)

@app.route('/')
def index():
    return'''<!dotype html>
    <html>
        <body>
            <h1><a herf="/">WEB</a></h1>
            <ol>
                <li><a href="/read/1">html</a></li>
                <li><a href="/read/2">css</a></li>
                <li><a href="/read/3">javascript</a></li>
            </ol>
        </body>
    </html>    '''
    '''

@app.route('/create/')
def create():
    return 'Create'