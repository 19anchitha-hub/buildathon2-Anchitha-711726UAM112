from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    food = None
    if request.method == "POST":
        food = request.form.get("food", "").strip()
    return render_template("food.html", food=food)


if __name__ == "__main__":
    app.run(debug=True, port=8000)
