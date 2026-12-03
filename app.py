from flask import Flask

app = Flask(__name__)

current_user = "userA"
DOCS = {1: "userA", 15: "userA", 16: "userB"}

def can_read(user, doc_id):
    owner = DOCS.get(doc_id)
    return owner is not None and owner == user

@app.route("/")
def home():
  return "Hello World"

@app.route("/doc/<int:number>")
def doc(number):
    if can_read(current_user, number):
        return f"Allowed: document {number}"
    return "Access denied", 403
