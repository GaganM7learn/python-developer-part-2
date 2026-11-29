
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>My First Website</title>
        </head>

        <body>
            <h1>Welcome to My Website</h1>

            <p>Hello! I am learning web development.</p>

            <a href="/about">About Me</a>
        </body>
    </html>
    """


@app.route("/about")
def about():
    return """
    <html>
        <head>
            <title>About Me</title>
        </head>

        <body>
            <h1>About Me</h1>

            <p>I am learning Python and Flask.</p>

            <a href="/">Go Back Home</a>
        </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)
