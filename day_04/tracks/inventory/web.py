from flask import Flask, render_template
from desktop import create_sample_inventory


app = Flask(__name__)
inventory = create_sample_inventory()
#inventory.findcode
#inventory.item list

@app.get("/")
def index():
    return  render_template("index.html")

@app.get("/products/")
def products():
    list = inventory.items
    return render_template("list.html",products=list)


@app.get("/<products>/<code>")
def product(code):
    products = inventory.find(code)
    return render_template("details.html",product=products)


app.run(debug=True)