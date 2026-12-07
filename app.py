from flask import Flask
app = Flask(__name__)
# static parameter 
@app.route("/")
def home():
    return "Home Page"

@app.route("/about")
def about():
    return "Welcome to about Page"

@app.route("/contact")
def contact():
    return "Welcome to contact Page"

# dynamic parameter   ---- 404 not found error mtlb ki kuch value glt diye ho jo uss tk oahuchi hi nhi hai
@app.route("/user/<name>")
def user(name):
    return f"Welcome to {name} Page"

# multiple dynamic parameter 
@app.route("/student/<name>/<course>")
def student(name,course):
    return f"{name} is learning / Enroll in {course} course"


if __name__ == "__main__":
    app.run(debug = True)

