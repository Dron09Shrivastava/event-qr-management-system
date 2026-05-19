from flask import Flask, render_template
from flask import redirect, request
from flask import jsonify, session
from config import Config

from database.db import get_db_connection

import bcrypt
import random
import qrcode

app = Flask(__name__)
app.secret_key = Config.SECRET_KEY

app.config.from_object(Config)

# =========================
# HELPER FUNCTION
# =========================

def generate_participant_id():

    number = random.randint(1000, 9999)

    return f"ACC2026_{number}"


# =========================
# USER ROUTES
# =========================

@app.route("/")
@app.route("/register")
def register():
    return render_template("register.html")


@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():

    if "participant_id" not in session:

        return redirect("/login")

    participant_id = session["participant_id"]

    qr_path = f"qr/{participant_id}.png"

    return render_template(
        "dashboard.html",
        participant_id=participant_id,
        qr_path=qr_path
    )


# =========================
# REGISTER API
# =========================

@app.route("/api/register", methods=["POST"])
def api_register():

    data = request.get_json()

    name = data["name"]
    email = data["email"]
    phone = data["phone"]
    address = data["address"]
    college = data["college"]
    branch = data["branch"]
    year = data["year"]
    password = data["password"]

    participant_id = generate_participant_id()

    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    conn = get_db_connection()

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO participants
            (
                participant_id,
                name,
                email,
                phone,
                address,
                college,
                branch,
                year,
                password_hash
            )
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """,
            (
                participant_id,
                name,
                email,
                phone,
                address,
                college,
                branch,
                year,
                hashed_password
            )
        )

        conn.commit()

        # GENERATE QR

        qr = qrcode.make(participant_id)

        qr.save(f"static/qr/{participant_id}.png")

        return jsonify({
            "success": True,
            "message": "Registration successful"
        })

    except Exception as e:

        app.logger.exception("Registration error")

        return jsonify({
            "success": False,
            "message": f"Registration failed: {e}"
        }), 500

    finally:

        cursor.close()
        conn.close()


# =========================
# LOGIN API
# =========================

@app.route("/api/login", methods=["POST"])
def api_login():

    data = request.get_json()

    email = data["email"]

    password = data["password"]

    conn = get_db_connection()

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            SELECT participant_id, password_hash
            FROM participants
            WHERE email = %s
            """,
            (email,)
        )

        user = cursor.fetchone()

        if user is None:

            return jsonify({
                "success": False,
                "message": "User not found"
            })

        participant_id = user[0]

        stored_password = user[1]

        password_valid = bcrypt.checkpw(
            password.encode("utf-8"),
            stored_password.encode("utf-8")
        )

        if not password_valid:

            return jsonify({
                "success": False,
                "message": "Invalid password"
            })

        session["participant_id"] = participant_id

        return jsonify({
            "success": True,
            "message": "Login successful"
        })

    except Exception as e:

        print(e)

        return jsonify({
            "success": False,
            "message": "Login failed"
        })

    finally:

        cursor.close()
        conn.close()


# =========================
# ADMIN ROUTES
# =========================

@app.route("/admin")
def admin_login():
    return render_template("admin-login.html")

@app.route("/admin/add-volunteer")
def add_volunteer_page():

    if "admin" not in session:

        return redirect("/admin")

    return render_template(
        "add-volunteer.html"
    )


@app.route("/admin/dashboard")
def admin_dashboard():

    if "admin" not in session:

        return redirect("/admin")

    return render_template("admin-dashboard.html")
@app.route("/admin/entry")
def entry_page():

    if "admin" not in session:

        return redirect("/admin")

    return render_template("entry.html")

@app.route("/admin/exit")
def exit_page():

    if "admin" not in session:

        return redirect("/admin")

    return render_template("exit.html")

@app.route("/admin/search")
def search_page():

    if "admin" not in session:

        return redirect("/admin")

    return render_template("search.html")

# =========================
# ADMIN LOGIN API
# =========================

@app.route("/api/admin/login", methods=["POST"])
def admin_api_login():

    data = request.get_json()

    email = data["email"]

    password = data["password"]

    conn = get_db_connection()

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            SELECT password_hash
            FROM admins
            WHERE email = %s
            """,
            (email,)
        )

        admin = cursor.fetchone()

        if admin is None:

            return jsonify({
                "success": False,
                "message": "Admin not found"
            })

        stored_password = admin[0]

        valid_password = bcrypt.checkpw(
            password.encode("utf-8"),
            stored_password.encode("utf-8")
        )

        if not valid_password:

            return jsonify({
                "success": False,
                "message": "Invalid password"
            })

        session["admin"] = email

        return jsonify({
            "success": True,
            "message": "Admin login successful"
        })

    except Exception as e:

        print(e)

        return jsonify({
            "success": False,
            "message": "Admin login failed"
        })

    finally:

        cursor.close()
        conn.close()


# =========================
# LOGOUT ROUTES
# =========================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


@app.route("/admin/logout")
def admin_logout():

    session.pop("admin", None)

    return redirect("/admin")

@app.route("/admin/users")
def registered_users_page():

    if "admin" not in session:

        return redirect("/admin")

    return render_template("users.html")


# =========================
# REGISTERED USERS API
# =========================

@app.route("/api/admin/users")
def api_registered_users():

    if "admin" not in session:

        return jsonify({
            "success": False,
            "message": "Unauthorized"
        })

    conn = get_db_connection()

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            SELECT
                participant_id,
                name,
                email,
                phone,
                college,
                branch,
                year
            FROM participants
            ORDER BY created_at DESC
            """
        )

        participants = cursor.fetchall()

        users = []

        for user in participants:

            users.append({

                "participant_id": user[0],
                "name": user[1],
                "email": user[2],
                "phone": user[3],
                "college": user[4],
                "branch": user[5],
                "year": user[6]
            })

        return jsonify({

            "success": True,

            "users": users
        })

    except Exception as e:

        print(e)

        return jsonify({
            "success": False,
            "message": "Failed to fetch users"
        })

    finally:

        cursor.close()
        conn.close()

# =========================
# ADMIN DASHBOARD STATS API
# =========================

@app.route("/api/admin/stats")
def api_admin_stats():

    if "admin" not in session:

        return jsonify({
            "success": False,
            "message": "Unauthorized"
        })

    conn = get_db_connection()

    cursor = conn.cursor()

    try:

        # TOTAL PARTICIPANTS

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM participants
            """
        )

        participants = cursor.fetchone()[0]

        # TOTAL VOLUNTEERS

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM volunteers
            """
        )

        volunteers = cursor.fetchone()[0]

        # TOTAL LOGS

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM attendance_logs
            """
        )

        logs = cursor.fetchone()[0]

        return jsonify({

            "success": True,

            "participants": participants,

            "volunteers": volunteers,

            "logs": logs
        })

    except Exception as e:

        print(e)

        return jsonify({
            "success": False,
            "message": "Failed to load stats"
        })

    finally:

        cursor.close()
        conn.close()

@app.route("/api/checked-in")
def checked_in_users():

    conn = get_db_connection()

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            SELECT DISTINCT
                p.participant_id,
                p.name,
                p.email,
                p.phone,
                p.college
            FROM participants p
            JOIN attendance_logs a
            ON p.participant_id = a.participant_id
            WHERE a.status = 'INSIDE'
            """
        )

        rows = cursor.fetchall()

        users = []

        for row in rows:

            users.append({

                "participant_id": row[0],
                "name": row[1],
                "email": row[2],
                "phone": row[3],
                "college": row[4]
            })

        return jsonify({

            "success": True,
            "users": users
        })

    except Exception as e:

        print(e)

        return jsonify({

            "success": False
        })

    finally:

        cursor.close()
        conn.close()

@app.route("/api/checked-out")
def checked_out_users():

    conn = get_db_connection()

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            SELECT DISTINCT
                p.participant_id,
                p.name,
                p.email,
                p.phone,
                p.college
            FROM participants p
            JOIN attendance_logs a
            ON p.participant_id = a.participant_id
            WHERE a.status = 'OUTSIDE'
            """
        )

        rows = cursor.fetchall()

        users = []

        for row in rows:

            users.append({

                "participant_id": row[0],
                "name": row[1],
                "email": row[2],
                "phone": row[3],
                "college": row[4]
            })

        return jsonify({

            "success": True,
            "users": users
        })

    except Exception as e:

        print(e)

        return jsonify({

            "success": False
        })

    finally:

        cursor.close()
        conn.close()

# =========================
# VOLUNTEER DASHBOARD STATS
# =========================

@app.route("/api/volunteer/stats")
def volunteer_stats():

    if "volunteer" not in session:

        return jsonify({
            "success": False,
            "message": "Unauthorized"
        })

    conn = get_db_connection()

    cursor = conn.cursor()

    try:

        # TOTAL PARTICIPANTS

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM participants
            """
        )

        participants = cursor.fetchone()[0]

        # CHECKED IN

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM (
            SELECT DISTINCT ON (participant_id)
            participant_id,
            status
            FROM attendance_logs
            ORDER BY participant_id, id DESC
            ) latest
            WHERE status = 'INSIDE'
            """
        )

        checked_in = cursor.fetchone()[0]

        # CHECKED OUT

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM (
            SELECT DISTINCT ON (participant_id)
            participant_id,
            status
            FROM attendance_logs
            ORDER BY participant_id, id DESC
            ) latest
            WHERE status = 'OUTSIDE'
            """
        )

        checked_out = cursor.fetchone()[0]

        return jsonify({

            "success": True,

            "participants": participants,

            "checked_in": checked_in,

            "checked_out": checked_out
        })

    except Exception as e:

        print(e)

        return jsonify({
            "success": False
        })

    finally:

        cursor.close()
        conn.close()

# =========================
# VOLUNTEER ROUTES
# =========================

@app.route("/volunteer")
def volunteer_login_page():

    return render_template(
        "volunteer-login.html"
    )


@app.route("/volunteer/dashboard")
def volunteer_dashboard():

    if "volunteer" not in session:

        return redirect("/volunteer")

    return render_template(
        "volunteer-dashboard.html"
    )

@app.route("/volunteer/logout")
def volunteer_logout():

    session.pop("volunteer", None)

    return redirect("/volunteer")

@app.route("/volunteer/entry")
def volunteer_entry():

    if "volunteer" not in session:

        return redirect("/volunteer")

    return render_template("entry.html")


@app.route("/volunteer/exit")
def volunteer_exit():

    if "volunteer" not in session:

        return redirect("/volunteer")

    return render_template("exit.html")


@app.route("/volunteer/search")
def volunteer_search():

    if "volunteer" not in session:

        return redirect("/volunteer")

    return render_template("search.html")


# =========================
# VOLUNTEER LOGIN API
# =========================

@app.route(
    "/api/volunteer/login",
    methods=["POST"]
)
def api_volunteer_login():

    data = request.get_json()

    email = data["email"]

    password = data["password"]

    conn = get_db_connection()

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            SELECT password_hash
            FROM volunteers
            WHERE email = %s
            """,
            (email,)
        )

        volunteer = cursor.fetchone()

        if volunteer is None:

            return jsonify({
                "success": False,
                "message": "Volunteer not found"
            })

        stored_password = volunteer[0]

        valid_password = bcrypt.checkpw(
            password.encode("utf-8"),
            stored_password.encode("utf-8")
        )

        if not valid_password:

            return jsonify({
                "success": False,
                "message": "Invalid password"
            })

        session["volunteer"] = email

        return jsonify({
            "success": True,
            "message": "Login successful"
        })

    except Exception as e:

        print(e)

        return jsonify({
            "success": False,
            "message": "Login failed"
        })

    finally:

        cursor.close()
        conn.close()


# =========================
# ADD VOLUNTEER API
# =========================

@app.route(
    "/api/admin/add-volunteer",
    methods=["POST"]
)
def api_add_volunteer():

    if "admin" not in session:

        return jsonify({
            "success": False,
            "message": "Unauthorized"
        })

    data = request.get_json()

    name = data["name"]

    email = data["email"]

    password = data["password"]

    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    conn = get_db_connection()

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO volunteers
            (
                name,
                email,
                password_hash,
                created_by
            )
            VALUES (%s, %s, %s, %s)
            """,
            (
                name,
                email,
                hashed_password,
                session["admin"]
            )
        )

        conn.commit()

        return jsonify({
            "success": True,
            "message": "Volunteer added"
        })

    except Exception as e:

        print(e)

        return jsonify({
            "success": False,
            "message": "Volunteer creation failed"
        })

    finally:

        cursor.close()
        conn.close()

# =========================
# ENTRY API
# =========================

@app.route("/api/checkin", methods=["POST"])
def api_checkin():

    data = request.get_json()

    participant_id = data["participant_id"]

    conn = get_db_connection()

    cursor = conn.cursor()

    try:

        # CHECK PARTICIPANT EXISTS

        cursor.execute(
            """
            SELECT participant_id
            FROM participants
            WHERE participant_id = %s
            """,
            (participant_id,)
        )

        participant = cursor.fetchone()

        if participant is None:

            return jsonify({
                "success": False,
                "message": "Participant not found"
            })

        # GET LATEST STATUS

        cursor.execute(
            """
            SELECT status
            FROM attendance_logs
            WHERE participant_id = %s
            ORDER BY id DESC
            LIMIT 1
            """,
            (participant_id,)
        )

        latest_record = cursor.fetchone()

        # PREVENT DUPLICATE ENTRY

        if latest_record and latest_record[0] == "INSIDE":

            return jsonify({
                "success": False,
                "message": "Participant already inside"
            })

        # INSERT ENTRY

        cursor.execute(
            """
            INSERT INTO attendance_logs
            (
                participant_id,
                check_in,
                status
            )
            VALUES (%s, NOW(), %s)
            """,
            (
                participant_id,
                "INSIDE"
            )
        )

        conn.commit()

        return jsonify({
            "success": True,
            "message": "Entry successful"
        })

    except Exception as e:

        print(e)

        return jsonify({
            "success": False,
            "message": "Entry failed"
        })

    finally:

        cursor.close()
        conn.close()


# =========================
# EXIT API
# =========================

@app.route("/api/checkout", methods=["POST"])
def api_checkout():

    data = request.get_json()

    participant_id = data["participant_id"]

    conn = get_db_connection()

    cursor = conn.cursor()

    try:

        # CHECK PARTICIPANT EXISTS

        cursor.execute(
            """
            SELECT participant_id
            FROM participants
            WHERE participant_id = %s
            """,
            (participant_id,)
        )

        participant = cursor.fetchone()

        if participant is None:

            return jsonify({
                "success": False,
                "message": "Participant not found"
            })

        # GET LATEST RECORD

        cursor.execute(
            """
            SELECT id, status
            FROM attendance_logs
            WHERE participant_id = %s
            ORDER BY id DESC
            LIMIT 1
            """,
            (participant_id,)
        )

        latest_record = cursor.fetchone()

        # NO ACTIVE ENTRY

        if latest_record is None:

            return jsonify({
                "success": False,
                "message": "No active entry found"
            })

        record_id = latest_record[0]

        latest_status = latest_record[1]

        # ALREADY OUTSIDE

        if latest_status == "OUTSIDE":

            return jsonify({
                "success": False,
                "message": "Participant already outside"
            })

        # UPDATE EXIT

        cursor.execute(
            """
            UPDATE attendance_logs
            SET
                check_out = NOW(),
                status = %s
            WHERE id = %s
            """,
            (
                "OUTSIDE",
                record_id
            )
        )

        conn.commit()

        return jsonify({
            "success": True,
            "message": "Exit successful"
        })

    except Exception as e:

        print(e)

        return jsonify({
            "success": False,
            "message": "Exit failed"
        })

    finally:

        cursor.close()
        conn.close()

# =========================
# SEARCH PARTICIPANT API
# =========================

@app.route("/api/search/<participant_id>")
def api_search_participant(participant_id):

    conn = get_db_connection()

    cursor = conn.cursor()

    try:

        # GET PARTICIPANT DETAILS

        cursor.execute(
            """
            SELECT
                participant_id,
                name,
                email,
                phone,
                college,
                branch,
                year
            FROM participants
            WHERE participant_id = %s
            """,
            (participant_id,)
        )

        participant = cursor.fetchone()

        if participant is None:

            return jsonify({
                "success": False,
                "message": "Participant not found"
            })

        participant_data = {

            "participant_id": participant[0],
            "name": participant[1],
            "email": participant[2],
            "phone": participant[3],
            "college": participant[4],
            "branch": participant[5],
            "year": participant[6]
        }

        # GET ATTENDANCE HISTORY

        cursor.execute(
            """
            SELECT
                check_in,
                check_out,
                status
            FROM attendance_logs
            WHERE participant_id = %s
            ORDER BY id DESC
            """,
            (participant_id,)
        )

        attendance_rows = cursor.fetchall()

        attendance_history = []

        for row in attendance_rows:

            attendance_history.append({

                "check_in": str(row[0]),
                "check_out": str(row[1]),
                "status": row[2]
            })

        return jsonify({

            "success": True,

            "participant": participant_data,

            "attendance": attendance_history
        })

    except Exception as e:

        print(e)

        return jsonify({
            "success": False,
            "message": "Search failed"
        })

    finally:

        cursor.close()
        conn.close()

# =========================
# MAIN
# =========================

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)