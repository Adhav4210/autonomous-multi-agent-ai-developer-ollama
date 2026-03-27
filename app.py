from flask import Flask, jsonify, request
import sqlite3

app = Flask(__name__)

# Connect to SQLite database
conn = sqlite3.connect('todo.db')
c = conn.cursor()

# Create table if it doesn't exist
c.execute('''CREATE TABLE IF NOT EXISTS todos
             (id INTEGER PRIMARY KEY, title TEXT, description TEXT)''')

@app.route('/todos', methods=['GET'])
def get_all_todos():
    c.execute("SELECT * FROM todos")
    rows = c.fetchall()
    return jsonify([{"id": row[0], "title": row[1], "description": row[2]} for row in rows])

@app.route('/todos', methods=['POST'])
def create_todo():
    data = request.get_json()
    c.execute("INSERT INTO todos (title, description) VALUES (?, ?)", 
              (data['title'], data['description']))
    conn.commit()
    return jsonify({"id": c.lastrowid}), 201

@app.route('/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    c.execute("SELECT * FROM todos WHERE id = ?", (todo_id,))
    row = c.fetchone()
    if row is None:
        return jsonify({"error": "Todo not found"}), 404
    return jsonify({"id": row[0], "title": row[1], "description": row[2]})

@app.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    data = request.get_json()
    c.execute("UPDATE todos SET title = ?, description = ? WHERE id = ?", 
              (data['title'], data['description'], todo_id))
    conn.commit()
    return jsonify({"id": todo_id})

@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    c.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
    conn.commit()
    return jsonify({"message": "Todo deleted"})

if __name__ == "__main__":
    app.run(debug=True)