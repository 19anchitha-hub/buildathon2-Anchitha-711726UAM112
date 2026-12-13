"""
🟡 MEDIUM · Exercise F2: Square of a number
Task: visiting /square/7 shows "7 × 7 = 49". Any number should work: /square/12 shows 144.

There is NO solution for this one: you write it. The starter code below already runs:
the home page works, but its link gives "404 Not Found" until you finish TODO 1 and 2.

Run it (terminal in the practice/flask/f2_square folder):
    python app.py
Then open http://127.0.0.1:8000 . Save the file and refresh the browser after each TODO.

Stuck? Ask your AI tutor: "I'm on TODO 1 of practice F2. Give me one hint, not the answer."
"""
from flask import Flask

app = Flask(__name__)
@app.route("/")
def home():
    return "<h1>Welcome to Flask Home Page!</h1>"
# TODO 1: Create a route for square
@app.route("/square/<int:n>")
def square(n):

    # TODO 2: Calculate square
    result = n * n

    # TODO 3: Add link back to home page
    return f"""
    <h1>Square Calculator</h1>
    <h2>{n} x {n} = {result}</h2>
    <a href="/">Home</a>
    """

# TODO 4: Create a route for cube
@app.route("/cube/<int:n>")
def cube(n):
    result = n * n * n
    return f"<h1>{n} x {n} x {n} = {result}</h1><a href='/'>Home</a>"
if __name__ == "__main__":
    app.run(debug=True, port=8000)
