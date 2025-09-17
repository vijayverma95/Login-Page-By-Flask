from flask import Flask, request, redirect, url_for, session
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash   # 👈 Add here

app = Flask(__name__)
app.secret_key = "supersecret"


# ✅ Connect to MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",         # change to your MySQL username
    password="password", # change to your MySQL password
    database="flask_users"
)
cursor = db.cursor(dictionary=True)

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        # ✅ Check from MySQL
        cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
        user = cursor.fetchone()

        if user:
            session["user"] = user["username"]
            return redirect(url_for("welcome"))
        else:
            return "<h3 style='color:red;text-align:center;'>❌ Invalid Credentials</h3><a href='/'>Back</a>"

    return '''
        <h2 style="text-align:center; margin-top:40px;">Login Page</h2>
        <form method="POST" style="max-width:350px; margin:auto; background:white; padding:30px; border-radius:10px; box-shadow:0px 0px 15px rgba(0,0,0,0.1);">
            <input type="text" name="username" placeholder="Enter Username" required><br>
            <input type="password" name="password" placeholder="Enter Password" required><br>
            <input type="submit" value="Login">
            <p style="margin-top:15px;">Don't have an account? <a href="/register">Register Here</a></p>
        </form>
    '''

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        firstname = request.form.get("firstname")
        lastname = request.form.get("lastname")
        email = request.form.get("email")
        username = request.form.get("username")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")

        # Validation
        cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
        if cursor.fetchone():
            return "<h3 style='color:red;text-align:center;'>❌ Username already exists.</h3><a href='/register'>Back</a>"

        if password != confirm_password:
            return "<h3 style='color:red;text-align:center;'>⚠️ Passwords do not match.</h3><a href='/register'>Back</a>"

        # ✅ Insert into MySQL
        sql = "INSERT INTO users (firstname, lastname, email, username, password) VALUES (%s, %s, %s, %s, %s)"
        values = (firstname, lastname, email, username, password)
        cursor.execute(sql, values)
        db.commit()

        return f"<h2 style='color:green;text-align:center;'>✅ Registration Successful! <a href='/'>Login Now</a></h2>"

    return '''
        <h2 style="text-align:center; margin-top:30px;">Create a New Account</h2>
        <form method="POST" style="max-width:400px; margin:auto; background:#808080; padding:30px; border-radius:12px; box-shadow:0px 0px 15px rgba(0,0,0,0.1);">
            <input type="text" name="firstname" placeholder="First Name" required><br>
            <input type="text" name="lastname" placeholder="Last Name" required><br>
            <input type="email" name="email" placeholder="Email Address" required><br>
            <input type="text" name="username" placeholder="Choose Username" required><br>
            <input type="password" name="password" placeholder="Password" required><br>
            <input type="password" name="confirm_password" placeholder="Confirm Password" required><br>
            <input type="submit" value="Register">
        </form>
    '''

@app.route("/welcome")
def welcome():
    if "user" in session:
        cursor.execute("SELECT * FROM users WHERE username=%s", (session["user"],))
        u = cursor.fetchone()
        return f'''
            <h2>🎉 Welcome, {u["firstname"]} {u["lastname"]}!</h2>
            <p>Email: {u["email"]}</p>
            <a href="{url_for('logout')}">Logout</a>
        '''
    return redirect(url_for("login"))

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
