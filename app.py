from flask import Flask, render_template, jsonify
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("team.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def home():

    conn = get_db()

    members = conn.execute(
        "SELECT * FROM team"
    ).fetchall()

    conn.close()

    return render_template(
        "index.html",
        members=members
    )


@app.route("/toggle/<int:id>", methods=["POST"])
def toggle_status(id):

    conn = get_db()

    member = conn.execute(
        "SELECT available FROM team WHERE id=?",
        (id,)
    ).fetchone()

    new_status = 0 if member["available"] else 1

    conn.execute(
        """
        UPDATE team
        SET available=?
        WHERE id=?
        """,
        (new_status,id)
    )

    conn.commit()

    available_count = conn.execute(
        """
        SELECT COUNT(*)
        FROM team
        WHERE available=1
        """
    ).fetchone()[0]

    busy_count = conn.execute(
        """
        SELECT COUNT(*)
        FROM team
        WHERE available=0
        """
    ).fetchone()[0]

    conn.close()

    return jsonify({
        "status":new_status,
        "available_count":available_count,
        "busy_count":busy_count
    })


if __name__ == "__main__":
    app.run(debug=True)