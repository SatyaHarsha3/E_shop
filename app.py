from flask import Flask
app=Flask(__name__)
@app.route("/")
def home():
    return "welcome to shop"
@app.route("/")
def login():
    return "login comming soon"
@app.route("/products")
def product():
    return "product comming soon"
@app.route("/cart")
def cart():
    return "cart comming soon"

if __name__=="__main__":
    app.run(debug=True)

