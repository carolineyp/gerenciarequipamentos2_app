from flask import Flask

app = Flask(__name__)

from gerenciar.routes import login