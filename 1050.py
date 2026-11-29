
from flask import Flask, request

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>My Website</h1>
    <a href="/contact">Contact Us</a>
    """


@app.route("/contact", methods=["GET", "POST"])
def contact():

    if request.method == "POST":

        # TODO 1: Get the name from the submitted form

        # TODO 2: Get the message from the submitted form

        # TODO 3: Return a thank-you message

        pass

    return """
    <h1>Contact Us</h1>

    <form action="/contact" method="POST">

        <label>Your Name:</label>
        <input type="text" name="name" required>

        <br><br>

        <label>Your Message:</label>
        <textarea name="message" required></textarea>

        <br><br>

        <button type="submit">Submit Message</button>

    </form>
    """


if __name__ == "__main__":
    app.run(debug=True)
