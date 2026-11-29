from flask import Flask

app = Flask(__name__)


@app.route("/")
def home() -> str:
    return '<h1>Home Page</h1><a href="/about">Go to About</a>'


@app.route("/about")
def about() -> str:
    return '<h1>About Page</h1><a href="/">Back to Home</a>'


if __name__ == "__main__":
    app.run(debug=True)