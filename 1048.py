from flask import Flask, request
app = Flask(__name__)
### Me

@app.route("/")

def home():
    return"""
    <h1>My Website</h1>
    <a href="/contact">Contact Us</a>
    """

@app.route("/contact" , methods=["GET" , "POST"])

def contact():
    if request.method == "POST":
        pass

    return """
    <h1>Contact Us</h1>
    <form action="/contact" method="POST">
        <label>Your Name:</label>
        <textarea name="message" required></textarea>
        <br><br>
        <button type= "submit">Submit Message</button>
    </form>
    """

if __name__ == "__main__":
    app.run(debug=True)