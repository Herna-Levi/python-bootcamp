# TODO: Import Flask and escape (from markupsafe)
# TODO: Create the app

# TODO: "/" returns "Welcome to my site"
# TODO: "/about" returns one sentence about you
# TODO: "/hello/<name>" returns "Hello, <name>!" with the name escaped

# TODO: Run the app only when this file runs directly

from flask import Flask

app = Flask(__name__)


@app.get("/")
def home():
    return "Welcome to my site!"

@app.get("/about")
def about():
    return "My first Python website"

@app.get("/hello/<name>")
def hello(name):
    return f"Hello, {name}!"

if __name__ == "__main__":
    app.run(debug=True)