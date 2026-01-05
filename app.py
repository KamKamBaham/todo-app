# Todo App - Web Version
# This creates a website you can use in your browser!

from flask import Flask, render_template, request, redirect

# Create the web app
app = Flask(__name__)

# File where todos are saved (same as our CLI app!)
SAVE_FILE = "todos.txt"


def load_todos():
    """Load todos from the file"""
    try:
        with open(SAVE_FILE, "r") as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        return []


def save_todos(todos):
    """Save todos to the file"""
    with open(SAVE_FILE, "w") as file:
        for todo in todos:
            file.write(todo + "\n")


# ROUTES - These define what happens when you visit different URLs

@app.route("/")
def home():
    """Main page - shows all todos"""
    todos = load_todos()
    return render_template("index.html", todos=todos)


@app.route("/add", methods=["POST"])
def add():
    """Add a new todo (called when form is submitted)"""
    todo = request.form.get("todo")  # Get the text from the form
    if todo:  # Only add if not empty
        todos = load_todos()
        todos.append(todo)
        save_todos(todos)
    return redirect("/")  # Go back to main page


@app.route("/done/<int:index>")
def done(index):
    """Mark a todo as done (delete it)"""
    todos = load_todos()
    if 0 <= index < len(todos):
        todos.pop(index)
        save_todos(todos)
    return redirect("/")  # Go back to main page


# Start the web server
if __name__ == "__main__":
    print("Starting Todo App...")
    print("Open your browser to: http://127.0.0.1:8080")
    app.run(host="127.0.0.1", port=8080, debug=True)
