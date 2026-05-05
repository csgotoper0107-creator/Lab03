import requests
from flask import Flask, render_template, request, redirect, url_for
app = Flask(__name__)
API_URL = "http://127.0.0.1:8000"

@app.route("/")
def index():
    response = requests.get(f"{API_URL}/members")
    members = response.json()
    return render_template("index.html", members=members)


@app.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        data = {
            "full_name": request.form["full_name"],
            "phone": request.form["phone"],
            "subscription_type": request.form["subscription_type"],
            "start_date": request.form["start_date"],
            "price": float(request.form["price"])
        }

        response = requests.post(f"{API_URL}/members", json=data)
        if response.status_code == 201:
            return redirect(url_for("index"))
        else:
            return f"Ошибка: {response.text}", 400

    return render_template("create.html")


@app.route("/edit/<int:member_id>", methods=["GET", "POST"])
def edit(member_id):
    if request.method == "POST":
        data = {
            "full_name": request.form["full_name"],
            "phone": request.form["phone"],
            "subscription_type": request.form["subscription_type"],
            "start_date": request.form["start_date"],
            "price": float(request.form["price"])
        }
        response = requests.put(f"{API_URL}/members/{member_id}", json=data)
        if response.status_code == 200:
            return redirect(url_for("index"))
        else:
            return f"Ошибка: {response.text}", 400

    response = requests.get(f"{API_URL}/members/{member_id}")
    member = response.json()
    return render_template("edit.html", member=member)


@app.route("/delete/<int:member_id>")
def delete(member_id):
    requests.delete(f"{API_URL}/members/{member_id}")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(port=5000, debug=True)