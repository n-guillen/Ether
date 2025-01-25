from flask import Flask
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Import all of the api routes
from .routes import *