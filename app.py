from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        name = request.form["name"]
        sap = request.form["sap"]
        age = request.form["age"]
        marks = request.form["marks"]

        return f"""
        <h2>Student Details</h2>
        Name: {name}<br>
        SAP ID: {sap}<br>
        Age: {age}<br>
        Marks: {marks}
        """

    return render_template("index.html")


if __name__ == "__main__":
    app.run()