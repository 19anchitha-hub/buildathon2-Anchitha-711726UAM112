"""
My Buildathon 2 project (Flask)
RainRelay - Community Umbrella Sharing System
Run (terminal inside the project-flask folder):
    python app.py
Then open http://127.0.0.1:8000   (Ctrl+C to stop)

This boilerplate already works: a home page with a form that adds items to a list,
plus an About page. Replace the example parts with YOUR idea.

Folders:
    templates/   your HTML pages (base.html = the shared layout)
    static/      your CSS (and images)
"""
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# ---------- Data ----------
# A simple list instead of a database. It's emptied when the server restarts, which is fine for today.
umbrellas = [
    {"id": 1, "location": "College Library", "status": "Available"},
    {"id": 2, "location": "Main Entrance", "status": "Available"},
    {"id": 3, "location": "Canteen", "status": "Available"}
]


# ---------- Pages ----------
@app.route("/")
def home():
    # TODO: rename it and store what your app needs
    
    # TODO: pass whatever your page needs to show
    return render_template("index.html", umbrellas=umbrellas)

@app.route("/add", methods=["POST"])
def add():
    # The form's <input name="item"> arrives here
    item = request.form.get("item", "").strip()
    if item:
        umbrellas.append({
        "id": len(umbrellas) + 1,
        "location": item,
        "status": "Available"
    })

    return redirect(url_for("home"))   # go back to the home page


@app.route("/about")
def about():
    return render_template("about.html")


# TODO: add your own routes here, for example:
# @app.route("/stats")
# def stats():
#     return render_template("stats.html", ...)
@app.route("/borrow/<int:umbrella_id>")
def borrow(umbrella_id):
    for umbrella in umbrellas:
        if umbrella["id"] == umbrella_id:
            if umbrella["status"] == "Available":
                umbrella["status"] = "Borrowed"
            break
    return redirect(url_for("home"))
@app.route("/return/<int:umbrella_id>")
def return_umbrella(umbrella_id):
    for umbrella in umbrellas:
        if umbrella["id"] == umbrella_id:
            if umbrella["status"] == "Borrowed":
                umbrella["status"] = "Available"
            break
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True, port=8000)
