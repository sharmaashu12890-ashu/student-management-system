
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

students = []

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form["name"]
        marks = request.form["marks"]

        students.append({
            "name": name,
            "marks": marks
        })

        return {"message": "Student added successfully"}

        return redirect("/view")

    return render_template("add.html")


@app.route("/view")
def view():
    return render_template("view.html", students=students)


@app.route("/update/<int:id>", methods=["GET", "POST"])
def update(id):
    if request.method == "POST":
        students[id]["marks"] = request.form["marks"]
        return redirect("/view")

    return render_template("update.html", student=students[id])


@app.route("/delete/<int:id>")
def delete(id):
    students.pop(id)
    return redirect("/view")


if __name__ == "__main__":
    app.run(debug=True)