from flask import Flask, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "supersecret"

# Temporary user store (in-memory dictionary)
users = {
    "admin": {"password": "123", "firstname": "Admin", "lastname": "User", "email": "admin@test.com"}
}


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username in users and users[username]["password"] == password:
            session["user"] = username
            return redirect(url_for("welcome"))
        else:
            return '''
            <html>
            <head><title>Login Failed</title></head>
            <body style="text-align:center; margin-top:100px; background-color:#f8d7da;">
                <div style="display:inline-block; padding:20px; background:#f8d7da; border:1px solid #f5c6cb; border-radius:8px;">
                    <h3 style="color:#721c24;">Invalid Credentials, Try again</h3>
                    <a href="/" style="padding:10px 20px; background:#007bff; color:white; text-decoration:none; border-radius:5px;">Back to Login</a>
                </div>
            </body>
            </html>
            '''

    # GET request → show login page
    return '''
        <h2>Login Page</h2>
        <form method="POST">
            Username: <input type="text" name="username"><br>
            Password: <input type="password" name="password"><br>
            <input type="submit" value="Login">
        </form>
        <p>Don't have an account? <a href="/register">Register Here</a></p>
        <style>
            body { font-family: Arial; background:#f4f4f4; text-align:center; margin-top:100px; }
            form { background:white; padding:20px; border-radius:10px; box-shadow:0px 0px 10px rgba(0,0,0,0.1);}
            input { padding:10px; margin:5px; width:200px; border:1px solid #ccc; border-radius:5px; }
            input[type=submit] { background:#28a745; color:white; cursor:pointer; }
            input[type=submit]:hover { background:#218838; }
        </style>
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
        if username in users:
            return "<h3>Username already exists. Try another one.</h3><a href='/register'>Back</a>"
        if password != confirm_password:
            return "<h3>Passwords do not match. Try again.</h3><a href='/register'>Back</a>"

        # Save user in dictionary
        users[username] = {
            "firstname": firstname,
            "lastname": lastname,
            "email": email,
            "password": password
        }

        return "<h3>Registration successful! <a href='/'>Login Now</a></h3>"

    return '''
        <h2>Register</h2>
        <form method="POST">
            First Name: <input type="text" name="firstname" required><br>
            Last Name: <input type="text" name="lastname" required><br>
            Email: <input type="email" name="email" required><br>
            Username: <input type="text" name="username" required><br>
            Password: <input type="password" name="password" required><br>
            Confirm Password: <input type="password" name="confirm_password" required><br>
            <input type="submit" value="Register">
        </form>
        <p>Already have an account? <a href="/">Login Here</a></p>
        <style>
            body { font-family: Arial; background:#f4f4f4; text-align:center; margin-top:50px; }
            form { background:white; padding:20px; border-radius:10px; box-shadow:0px 0px 10px rgba(0,0,0,0.1);}
            input { padding:10px; margin:5px; width:250px; border:1px solid #ccc; border-radius:5px; }
            input[type=submit] { background:#007bff; color:white; cursor:pointer; }
            input[type=submit]:hover { background:#0056b3; }
        </style>
    '''


@app.route("/welcome")
def welcome():
    if "user" in session:
        u = users[session["user"]]
        return f'''
        <h2>Welcome, {u["firstname"]} {u["lastname"]}!</h2>
        <p>Email: {u["email"]}</p>
        <a href="{url_for('logout')}">Logout</a>
        <style>
            body {{ background:#e9f7ef; text-align:center; font-family:Arial; margin-top:100px; }}
            h2 {{ color:#155724; }}
            a {{ display:inline-block; margin-top:20px; padding:10px 20px; background:#dc3545; color:white;
                 text-decoration:none; border-radius:5px; font-weight:bold; }}
            a:hover {{ background:#c82333; }}
        </style>
        '''
    return redirect(url_for("login"))


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
