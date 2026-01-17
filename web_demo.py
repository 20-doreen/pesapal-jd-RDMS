from flask import Flask, render_template, request, redirect
from rdbms import Database

app = Flask(__name__)
db = Database()

# Create tables
try:
    db.execute("CREATE TABLE users (id INT PRIMARY KEY, name TEXT);")
except: pass
try:
    db.execute("CREATE TABLE orders (id INT PRIMARY KEY, user_id INT, item TEXT);")
except: pass

# Sample data
try:
    db.execute("INSERT INTO users VALUES (1, 'Doreen');")
    db.execute("INSERT INTO users VALUES (2, 'John');")
    db.execute("INSERT INTO orders VALUES (1, 1, 'Laptop');")
    db.execute("INSERT INTO orders VALUES (2, 2, 'Phone');")
except: pass

@app.route("/")
def home():
    users = db.execute("SELECT * FROM users;")
    return render_template("index.html", users=users)

@app.route("/add", methods=["POST"])
def add_user():
    id_ = request.form.get("id")
    name = request.form.get("name")
    if not id_ or not name:
        return "ID and Name required", 400
    try:
        db.execute(f"INSERT INTO users VALUES ({id_}, '{name}');")
    except Exception as e:
        return f"Error adding user: {e}", 400
    return redirect("/")

@app.route("/update", methods=["POST"])
def update_user():
    old_id = request.form.get("old_id")
    new_id = request.form.get("new_id")
    name = request.form.get("name")

    if not old_id or not new_id or not name:
        return "Missing data", 400

    try:
        # Single query to update both ID and name
        db.execute(f"UPDATE users SET id={new_id}, name='{name}' WHERE id={old_id};")
    except Exception as e:
        return f"Error updating user: {e}", 400

    return redirect("/")

@app.route("/delete", methods=["POST"])
def delete_user():
    id_ = request.form.get("id")
    if not id_:
        return "Missing ID", 400
    try:
        db.execute(f"DELETE FROM users WHERE id={id_};")
    except Exception as e:
        return f"Error deleting user: {e}", 400
    return redirect("/")

@app.route("/join")
def join_view():
    rows = db.execute("SELECT * FROM users JOIN orders ON users.id=orders.user_id;")
    return render_template("join.html", rows=rows)

if __name__ == "__main__":
    app.run(debug=True)
