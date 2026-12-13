from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h2>Welcome!</h2>
    <p>Try calculating a square: <a href="/square/5">Square of 5</a></p>
    """

@app.route('/square/<int:number>')
def square(number):
    result = number * number
    return f"""
    <p>{number} x {number} = {result}</p>
    <a href="/">Back to Home</a>
    """

if __name__ == '__main__':
    app.run(debug=True)
    