from gerenciar import app
from flask import render_template, url_for

@app.route("/")
def login():
    usuario = "amigo usuário"
    return render_template("login.html", usuario=usuario)

@app.route("/cadastrar")
def cadastrar():

    return render_template("cadastro.html")

@app.route("/saudacoes")
def saudacoes():
    return render_template("saudaçoes.html")

@app.route("/recuperaçaosenha")
def recuperaçaosenha():
    return render_template("recuperaçaosenha.html")

@app.route("/home")
def home():
    return render_template("home.html")