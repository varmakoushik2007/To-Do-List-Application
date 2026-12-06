from flask import Flask, render_template_string, request, redirect
import json
import os

app = Flask(__name__)

FILE = "tasks.json"

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>My To-Do List</title>
<meta name="viewport" content="width=device-width, initial-scale=1">

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: linear-gradient(135deg, #667eea, #764ba2);
    min-height: 100vh;
    padding: 40px 15px;
}

.container {
    max-width: 650px;
    margin: auto;
    background: white;
    padding: 30px;
    border-radius: 20px;
    box-shadow: 0 15px 40px rgba(0,0,0,0.2);
}

.header {
    text-align: center;
    margin-bottom: 30px;
}

.header h1 {
    color: #5145cd;
    font-size: 32px;
    margin-bottom: 8px;
}

.header p {
    color: #777;
}

.stats {
    display: flex;
    gap: 12px;
    margin-bottom: 25px;
}

.stat {
    flex: 1;
    background: #f1f0ff;
    padding: 18px 8px;
    border-radius: 12px;
    text-align: center;
}

.stat h2 {
    color: #5145cd;
    margin: 0;
}

.stat p {
    color: #777;
    margin-bottom: 0;
    font-size: 13px;
}

.add-form {
    display: flex;
    gap: 10px;
    margin-bottom: 25px;
}

input {
    flex: 1;
    min-width: 0;
    padding: 14px;
    border: 2px solid #e5e5f5;
    border-radius: 10px;
    outline: none;
    font-size: 15px;
}

input:focus {
    border-color: #6658df;
}

button {
    border: none;
    cursor: pointer;
    border-radius: 10px;
    font-weight: bold;
}

.add-btn {
    background: #6255dc;
    color: white;
    padding: 14px 20px;
}

.task {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 16px;
    background: #f8f8fc;
    border-radius: 12px;
    margin-bottom: 12px;
}

.task-name {
    flex: 1;
    overflow-wrap: anywhere;
    color: #333;
}

.done {
    text-decoration: line-through;
    color: #999;
}

.delete-btn {
    background: #ffe8e8;
    color: #e34b4b;
    padding: 9px 12px;
}

.empty {
    text-align: center;
    color: #999;
    padding: 30px 10px;
}

.footer {
    text-align: center;
    margin-top: 25px;
    color: #999;
    font-size: 13px;
}

@media(max-width: 450px) {
    .container {
        padding: 20px;
    }

    .header h1 {
        font-size: 26px;
    }

    .add-btn {
        padding: 12px;
    }
}
</style>
</head>

<body>

<div class="container">

    <div class="header">
        <h1>✨ My To-Do List</h1>
        <p>Organize your day. Achieve your goals!</p>
    </div>

    <div class="stats">
        <div class="stat">
            <h2>{{ total }}</h2>
            <p>Total Tasks</p>
        </div>

        <div class="stat">
            <h2>{{ pending }}</h2>
            <p>Pending</p>
        </div>

        <div class="stat">
            <h2>{{ completed }}</h2>
            <p>Completed</p>
        </div>
    </div>

    <form class="add-form" action="/add" method="POST">
        <input type="text" name="task"
               placeholder="Enter a new task..." required>
        <button class="add-btn">+ Add</button>
    </form>

    <h3>📋 My Tasks</h3>

    {% if tasks %}
        {% for task in tasks %}
        <div class="task">

            <form action="/toggle/{{ loop.index0 }}" method="POST">
                <input type="checkbox"
                       onchange="this.form.submit()"
                       {% if task.done %}checked{% endif %}>
            </form>

            <span class="task-name {% if task.done %}done{% endif %}">
                {{ task.name }}
            </span>

            <form action="/delete/{{ loop.index0 }}" method="POST">
                <button class="delete-btn">Delete</button>
            </form>

        </div>
        {% endfor %}
    {% else %}
        <div class="empty">
            <h2>📝</h2>
            <p>No tasks yet. Add your first task!</p>
        </div>
    {% endif %}

    <div class="footer">
        Made with ❤️ using Python Flask
    </div>

</div>

</body>
</html>
"""


def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []


def save_tasks():
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)


tasks = load_tasks()


@app.route("/")
def home():
    total = len(tasks)
    completed = sum(1 for t in tasks if t["done"])
    pending = total - completed

    return render_template_string(
        HTML,
        tasks=tasks,
        total=total,
        pending=pending,
        completed=completed
    )


@app.route("/add", methods=["POST"])
def add():
    name = request.form.get("task", "").strip()

    if name:
        tasks.append({"name": name, "done": False})
        save_tasks()

    return redirect("/")


@app.route("/toggle/<int:index>", methods=["POST"])
def toggle(index):
    if 0 <= index < len(tasks):
        tasks[index]["done"] = not tasks[index]["done"]
        save_tasks()

    return redirect("/")


@app.route("/delete/<int:index>", methods=["POST"])
def delete(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
        save_tasks()

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
  
