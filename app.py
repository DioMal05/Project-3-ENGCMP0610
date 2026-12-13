#portfolio web page

# Import
from flask import Flask, render_template

app = Flask(__name__)


# Home page: About.
@app.route("/")
def about():
    return render_template("about.html")


# Resume page.
@app.route("/resume")
def resume():
    return render_template("resume.html")


# Portfolio page.
@app.route("/portfolio")
def portfolio():
    return render_template("portfolio.html")


if __name__ == "__main__":
    app.run(debug=True)
