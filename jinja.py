from flask import Flask, render_template

app = Flask(__name__)

#1.Using Variables

# @app.route("/")
# def home():
#     return render_template("home.html", name = "John",age = 47)

# @app.route("/welcome")
# def welcome():
#     return render_template("greetings.html",username = "Mary", location = "Nairobi")


@app.route("/")
def profile():
    student = {"name":"Mark Mariga","department":"Programming","course":"Software Development"}

    return render_template("home.html", student = student )
















if __name__ == "__main__":
    app.run(debug=True)

