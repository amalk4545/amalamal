from flask import Flask
app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello World! from Amal Krishna !!!!! Welcome to GitOps World !!!!"
