from flask import Flask, render_template, request, redirect, session
import sqlite3
import hashlib

app = Flask(__name__)
app.secret_key = "ctf_secret_key"

challenges = [
    {
        "id": 1,
        "name": "inject me",
        "category": "web hacking",
        "points": 100,
        "difficulty": 2,
        "description": "Questo sito ha un problema... prova a fare il login con username ' OR '1'='1 e qualsiasi password. Riesci ad entrare? Trova la flag nascosta nel database.",
        "flag": "flag{sql_injection_works}"
    },
    {
        "id": 2,
        "name": "caesar's ghost",
        "category": "crittografia",
        "points": 75,
        "difficulty": 1,
        "description": "Ho intercettato questo messaggio cifrato: 'iodj{fdhvdu_flskhu}'. Qualcuno ha usato il cifrario di Cesare con uno shift di 3. Riesci a decifrarlo?",
        "flag": "flag{caesar_cipher}"
    },
    {
        "id": 3,
        "name": "invisible ink",
        "category": "steganografia",
        "points": 150,
        "difficulty": 2,
        "description": "Questo testo sembra normale... ma nasconde qualcosa.\n\nBe‌n‌ven‌u‌to ‌n‌el‌ ‌CTF.‌ ‌Buona‌ f‌o‌rtu‌n‌a‌ a‌ ‌t‌u‌tt‌i‌ i‌ ‌pa‌rteci‌p‌an‌ti.\n\nHint: analizza il testo con Python cercando caratteri invisibili, oppure incollalo qui: https://330k.github.io/misc_tools/unicode_steganography.html",
        "flag": "flag{hidden_in_image}"
    },
    {
        "id": 4,
        "name": "unreadable.py",
        "category": "reverse engineering",
        "points": 200,
        "difficulty": 3,
        "description": "Questo script Python è stato offuscato. Analizzalo e scopri cosa fa veramente.\n\nexec(chr(112)+chr(114)+chr(105)+chr(110)+chr(116)+chr(40)+chr(39)+chr(102)+chr(108)+chr(97)+chr(103)+chr(123)+chr(114)+chr(51)+chr(118)+chr(51)+chr(114)+chr(115)+chr(51)+chr(125)+chr(39)+chr(41))",
        "flag": "flag{r3v3rs3}"
    },
]

def get_db():
    conn = sqlite3.connect("ctf.db")
    conn.row_factory = sqlite3.Row
    return conn

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def get_user_points(username):
    conn = get_db()
    result = conn.execute("SELECT SUM(points) as total FROM solved WHERE username = ?", (username,)).fetchone()
    conn.close()
    return result["total"] or 0

def get_solved(username):
    conn = get_db()
    rows = conn.execute("SELECT challenge_id FROM solved WHERE username = ?", (username,)).fetchall()
    conn.close()
    return [r["challenge_id"] for r in rows]

@app.route("/")
def index():
    if "user" not in session:
        return redirect("/login")
    points = get_user_points(session["user"])
    solved = get_solved(session["user"])
    return render_template("dashboard.html", user=session["user"], challenges=challenges, points=points, solved=solved)

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        password = hash_password(request.form["password"])
        conn = get_db()
        user = conn.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password)).fetchone()
        conn.close()
        if user:
            session["user"] = username
            return redirect("/")
        else:
            error = "username o password errati"
    return render_template("login.html", error=error)

@app.route("/register", methods=["GET", "POST"])
def register():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        password = hash_password(request.form["password"])
        try:
            conn = get_db()
            conn.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            conn.commit()
            conn.close()
            return redirect("/login")
        except sqlite3.IntegrityError:
            error = "username già esistente"
    return render_template("register.html", error=error)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

@app.route("/challenge/<int:id>", methods=["GET", "POST"])
def challenge(id):
    if "user" not in session:
        return redirect("/login")

    ch = next((c for c in challenges if c["id"] == id), None)
    if not ch:
        return redirect("/")

    solved = get_solved(session["user"])
    message = None
    message_type = None

    if request.method == "POST":
        flag = request.form["flag"].strip()
        if flag == ch["flag"]:
            if id not in solved:
                conn = get_db()
                conn.execute("INSERT INTO solved (username, challenge_id, points) VALUES (?, ?, ?)",
                           (session["user"], id, ch["points"]))
                conn.commit()
                conn.close()
            message = "✓ corretto! flag accettata."
            message_type = "correct"
        else:
            message = "✗ flag errata, riprova."
            message_type = "wrong"

    return render_template("challenge.html",
                         challenge=ch,
                         user=session["user"],
                         message=message,
                         message_type=message_type,
                         already_solved=id in solved)

@app.route("/scoreboard")
def scoreboard():
    if "user" not in session:
        return redirect("/login")
    conn = get_db()
    rows = conn.execute("""
        SELECT username, SUM(points) as total 
        FROM solved 
        GROUP BY username 
        ORDER BY total DESC
    """).fetchall()
    conn.close()
    return render_template("scoreboard.html", scores=rows, user=session["user"])

if __name__ == "__main__":
    app.run(debug=True)