from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

books = [
    {"id": 1, "title": "Война и мир", "author": "Лев Толстой", "year": 1869},
    {"id": 2, "title": "Мастер и Маргарита", "author": "Михаил Булгаков", "year": 1967},
]
next_id = 3  

@app.route("/")
def index():
    return render_template("index.html", books=books)

@app.route("/add", methods=["GET", "POST"])
def add():
    global next_id
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        year = request.form.get("year", "").strip()
        if title and author and year.isdigit():
            books.append({
                "id": next_id,
                "title": title,
                "author": author,
                "year": int(year),
            })
            next_id += 1
            return redirect(url_for("index"))

    return render_template("add.html")

@app.route("/edit/<int:book_id>", methods=["GET", "POST"])
def edit(book_id):
    book = next((b for b in books if b["id"] == book_id), None)
    if book is None:
        return "Книга не найдена", 404
    if request.method == "POST":
        book["title"] = request.form.get("title", "").strip()
        book["author"] = request.form.get("author", "").strip()
        year = request.form.get("year", "").strip()
        if year.isdigit():
            book["year"] = int(year)
        return redirect(url_for("index"))
    return render_template("edit.html", book=book)

@app.route("/delete/<int:book_id>")
def delete(book_id):
    global books
    books = [b for b in books if b["id"] != book_id]
    return redirect(url_for("index"))
if __name__ == "__main__":
    app.run(debug=True)