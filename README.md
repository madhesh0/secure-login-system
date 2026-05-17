# Advanced Secure Login System

A secure authentication system built using Flask, bcrypt, SQLite, and session management following cybersecurity best practices.

---

## Features

- User Registration
- Secure Login Authentication
- Password Hashing using bcrypt
- SQLite Database Integration
- SQL Injection Protection
- Session Management
- Logout Feature
- Optional Two-Factor Authentication (2FA)
- Input Validation

---

## Technologies Used

- Python
- Flask
- bcrypt
- SQLite
- pyotp
- HTML
- Linux

---

## Project Structure

```text
advanced_secure_login/
│
├── app.py
├── users.db
├── README.md
├── .gitignore
└── venv/
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/advanced_secure_login.git
```

### Open Project Folder

```bash
cd advanced_secure_login
```

### Create Virtual Environment

```bash
python3 -m venv venv
```

### Activate Virtual Environment

```bash
source venv/bin/activate
```

### Install Required Libraries

```bash
pip install flask bcrypt pyotp
```

---

## Run Application

```bash
python3 app.py
```

---

## Open Browser

Visit:

```text
http://127.0.0.1:5000
```

---

## Authentication Workflow

```text
User Registration
        ↓
Password Hashing
        ↓
Store User in Database
        ↓
Login Verification
        ↓
Create Session
        ↓
Access Dashboard
        ↓
Logout
```

---

## Security Features

### Password Hashing

Passwords are securely hashed using bcrypt before storing in the database.

Example:

```python
bcrypt.hashpw(password.encode(), bcrypt.gensalt())
```

---

### SQL Injection Protection

Parameterized queries are used:

```python
cursor.execute(
    "SELECT * FROM users WHERE username=?",
    (username,)
)
```

This prevents malicious SQL injection attacks.

---

### Session Management

User sessions are managed securely using Flask sessions.

```python
session['user']
```

---

### Input Validation

The system validates:

- Username length
- Password length
- Empty fields

---

### Optional 2FA

The project supports OTP secret generation using pyotp.

Future enhancement:

- Google Authenticator integration
- OTP verification page

---

## Database

SQLite database file:

```text
users.db
```

Stores:

- Username
- Hashed Password
- OTP Secret

---

## Example Features

### Register User

```text
Username: madhesh
Password: M@dh3sh123
```

---

### Login

```text
Login Successful
```

---

### Logout

```text
Session Ended Successfully
```

---

## Skills Learned

- Authentication Systems
- Password Hashing
- Flask Development
- Database Security
- Session Handling
- SQL Injection Prevention
- Cybersecurity Best Practices

---

## Future Improvements

- Full Two-Factor Authentication
- Email Verification
- Password Reset
- CAPTCHA Protection
- Account Lockout System
- HTTPS Deployment
- Role-Based Authentication

---

## Author

Madhesh

---

## License

This project is for educational and ethical cybersecurity learning purposes only.
