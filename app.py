from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import mysql.connector

app = Flask(__name__)
app.secret_key = "blooddonation123"

# Database Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="yathin",
    database="blood_donation"
)

cursor = db.cursor()

# Home Page
@app.route("/")
def home():
    return render_template("home.html")

# Register Page
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = generate_password_hash(request.form["password"])

        cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
        existing_user = cursor.fetchone()

        if existing_user:
            flash("Email already registered!", "danger")
            return redirect(url_for("register"))

        sql = """
        INSERT INTO users(name, email, password)
        VALUES(%s, %s, %s)
        """

        cursor.execute(sql, (name, email, password))
        db.commit()

        flash("Registration Successful! Please login.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        cursor.execute(
            "SELECT * FROM users WHERE email=%s",
            (email,)
        )

        user = cursor.fetchone()

        if user:

            if check_password_hash(user[3], password):

                session["user_id"] = user[0]
                session["name"] = user[1]
                session["email"] = user[2]

                return redirect(url_for("dashboard"))

            else:

                flash("Incorrect Password!", "danger")
                return redirect(url_for("login"))

        else:

            flash("User Not Found!", "warning")
            return redirect(url_for("login"))

    return render_template("login.html")

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        name=session["name"]
    )

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))

@app.route("/donor", methods=["GET", "POST"])
def donor():

    # User must be logged in
    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        full_name = request.form["full_name"]
        age = request.form["age"]
        gender = request.form["gender"]
        blood_group = request.form["blood_group"]
        phone = request.form["phone"]
        city = request.form["city"]
        address = request.form["address"]
        last_donation_date = request.form["last_donation_date"]

        sql = """
        INSERT INTO donors
        (user_id, full_name, age, gender, blood_group, phone, city, address, last_donation_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            session["user_id"],
            full_name,
            age,
            gender,
            blood_group,
            phone,
            city,
            address,
            last_donation_date
        )

        cursor.execute(sql, values)
        db.commit()

        flash("Donor Registered Successfully!", "success")
        return redirect(url_for("dashboard"))

    return render_template("donor.html")

@app.route("/search", methods=["GET", "POST"])
def search():

    donors = []

    if request.method == "POST":

        blood_group = request.form["blood_group"]
        city = request.form["city"]

        sql = """
        SELECT full_name,
               blood_group,
               phone,
               city
        FROM donors
        WHERE blood_group=%s
        AND city=%s
        """

        cursor.execute(sql, (blood_group, city))

        donors = cursor.fetchall()

    return render_template("search.html", donors=donors)

@app.route("/request", methods=["GET", "POST"])
def blood_request():

    if request.method == "POST":

        patient_name = request.form["patient_name"]
        blood_group = request.form["blood_group"]
        units_required = request.form["units_required"]
        hospital = request.form["hospital"]
        city = request.form["city"]
        phone = request.form["phone"]
        emergency_level = request.form["emergency_level"]

        sql = """
        INSERT INTO blood_requests
        (patient_name, blood_group, units_required,
        hospital, city, phone, emergency_level)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            patient_name,
            blood_group,
            units_required,
            hospital,
            city,
            phone,
            emergency_level
        )

        cursor.execute(sql, values)
        db.commit()

        flash("Blood Request Submitted Successfully!", "success")
        return redirect(url_for("dashboard"))

    return render_template("request.html")

@app.route("/admin")
def admin():

    # Total Users
    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]

    # Total Donors
    cursor.execute("SELECT COUNT(*) FROM donors")
    total_donors = cursor.fetchone()[0]

    # Total Blood Requests
    cursor.execute("SELECT COUNT(*) FROM blood_requests")
    total_requests = cursor.fetchone()[0]

    # Donor List
    cursor.execute("""
        SELECT donor_id,
               full_name,
               blood_group,
               phone,
               city
        FROM donors
    """)

    donors = cursor.fetchall()

    # Blood Request List
    cursor.execute("""
        SELECT request_id,
               patient_name,
               blood_group,
               units_required,
               hospital,
               city,
               phone,
               emergency_level
        FROM blood_requests
    """)

    requests = cursor.fetchall()

    return render_template(
        "admin.html",
        total_users=total_users,
        total_donors=total_donors,
        total_requests=total_requests,
        donors=donors,
        requests=requests
    )
@app.route("/delete_donor/<int:donor_id>")
def delete_donor(donor_id):

    cursor.execute(
        "DELETE FROM donors WHERE donor_id=%s",
        (donor_id,)
    )

    db.commit()

    return redirect(url_for("admin"))

@app.route("/edit_donor/<int:donor_id>", methods=["GET", "POST"])
def edit_donor(donor_id):

    if request.method == "POST":

        full_name = request.form["full_name"]
        phone = request.form["phone"]
        city = request.form["city"]

        cursor.execute(
            """
            UPDATE donors
            SET full_name=%s,
                phone=%s,
                city=%s
            WHERE donor_id=%s
            """,
            (full_name, phone, city, donor_id)
        )

        db.commit()

        return redirect(url_for("admin"))

    cursor.execute(
        """
        SELECT donor_id,
               full_name,
               phone,
               city
        FROM donors
        WHERE donor_id=%s
        """,
        (donor_id,)
    )

    donor = cursor.fetchone()

    return render_template(
        "edit_donor.html",
        donor=donor
    )

if __name__ == "__main__":
    app.run(debug=True)