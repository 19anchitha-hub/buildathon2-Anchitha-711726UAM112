from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return (
        "<h1>Home</h1>"
        "<p>Welcome!</p>"
        "<a href='/about'>About me</a> | "
        "<a href='/hobbies'>My Hobbies</a>"
    )

@app.route("/about")
def about():
    return "<h1>About</h1><p>I am learning Flask.</p><a href='/'>Home</a>"

@app.route("/hobbies")
def hobbies():
    return "<h1>Hobbies</h1><p>I enjoy coding and reading.</p><a href='/'>Home</a>"
if __name__ == "__main__":
    app.run(debug=True)