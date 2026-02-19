from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///library.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Book(db.Model):

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    author = db.Column(db.String(200))


@app.route("/")
def home():

    books = Book.query.all()
    return render_template("index.html", books=books)


@app.route("/add", methods=["POST"])
def add_book():

    title = request.form["title"]
    author = request.form["author"]

    new_book = Book(title=title, author=author)

    db.session.add(new_book)
    db.session.commit()

    return redirect(url_for("home"))


@app.route("/delete/<int:id>")
def delete_book(id):

    book = Book.query.get(id)

    db.session.delete(book)
    db.session.commit()

    return redirect(url_for("home"))


if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    app.run(debug=True)
