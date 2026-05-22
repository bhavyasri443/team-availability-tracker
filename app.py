from flask import Flask, render_template, redirect
import sqlite3

app = Flask(__name__)

DATABASE = "team.db"

def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS team (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            available INTEGER DEFAULT 1
        )
    ''')

    cursor.execute("SELECT COUNT(*) FROM team")
    count = cursor.fetchone()[0]

    if count == 0:
        members = [
            ('Alex Rivers', 'Senior Developer', 1),
            ('Samantha Chen', 'UX Designer', 0),
            ('Jordan Taylor', 'Project Manager', 1),
            ('Maria Garcia', 'Marketing Lead', 0)
        ]

        cursor.executemany(
            "INSERT INTO team (name, role, available) VALUES (?, ?, ?)",
            members
        )

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM team")
    members = cursor.fetchall()

    conn.close()

    return render_template('index.html', members=members)

@app.route('/toggle/<int:user_id>')
def toggle(user_id):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT available FROM team WHERE id = ?",
        (user_id,)
    )

    current = cursor.fetchone()[0]

    new_value = 0 if current == 1 else 1

    cursor.execute(
        "UPDATE team SET available = ? WHERE id = ?",
        (new_value, user_id)
    )

    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/health')
def health():
    return "OK"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
