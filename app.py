from flask import (
    Flask,
    render_template_string,
    request,
    redirect,
    session,
    url_for
)

import sqlite3
import bcrypt
import pyotp


app = Flask(__name__)

app.secret_key = "super_secret_key"


# Database Setup

conn = sqlite3.connect(
    "users.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (

    username TEXT PRIMARY KEY,

    password BLOB,

    otp_secret TEXT
)
""")

conn.commit()


# HTML Templates

register_page = """
<h2>Register</h2>

<form method='POST'>

<input name='username' placeholder='Username' required><br><br>

<input type='password'
name='password'
placeholder='Password'
required><br><br>

<button type='submit'>Register</button>

</form>

<a href='/login'>Login</a>
"""


login_page = """
<h2>Login</h2>

<form method='POST'>

<input name='username'
placeholder='Username'
required><br><br>

<input type='password'
name='password'
placeholder='Password'
required><br><br>

<button type='submit'>Login</button>

</form>

<a href='/register'>Register</a>
"""


dashboard_page = """
<h2>Dashboard</h2>

<p>Welcome {{username}}</p>

<a href='/logout'>Logout</a>
"""


# Input Validation

def validate_input(username, password):

    if len(username) < 3:
        return False

    if len(password) < 6:
        return False

    return True


# Register Route

@app.route('/register', methods=['GET', 'POST'])

def register():

    if request.method == 'POST':

        username = request.form['username']

        password = request.form['password']


        if not validate_input(username, password):

            return "Invalid Input"


        hashed_password = bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt()
        )


        otp_secret = pyotp.random_base32()


        try:

            cursor.execute(
                "INSERT INTO users VALUES (?, ?, ?)",
                (
                    username,
                    hashed_password,
                    otp_secret
                )
            )

            conn.commit()

            return redirect('/login')

        except:

            return "User already exists"

    return render_template_string(register_page)


# Login Route

@app.route('/login', methods=['GET', 'POST'])

def login():

    if request.method == 'POST':

        username = request.form['username']

        password = request.form['password']


        cursor.execute(
            "SELECT password FROM users WHERE username=?",
            (username,)
        )

        user = cursor.fetchone()


        if user:

            stored_password = user[0]


            if bcrypt.checkpw(
                password.encode(),
                stored_password
            ):

                session['user'] = username

                return redirect('/dashboard')

        return "Invalid Credentials"

    return render_template_string(login_page)


# Dashboard Route

@app.route('/dashboard')

def dashboard():

    if 'user' not in session:

        return redirect('/login')

    return render_template_string(
        dashboard_page,
        username=session['user']
    )


# Logout Route

@app.route('/logout')

def logout():

    session.pop('user', None)

    return redirect('/login')


# Run Application

if __name__ == '__main__':

    app.run(debug=True)
