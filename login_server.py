from flask import Flask, request
import datetime

app = Flask(__name__)

# Simple HTML login page
@app.route("/")
def home():
    return '''
        <h2>Login Page</h2>
        <form method="POST" action="/login">
            Username: <input type="text" name="username"><br><br>
            Password: <input type="password" name="password"><br><br>
            <input type="submit" value="Login">
        </form>
    '''

# Handle login attempts
@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]
    ip = request.remote_addr
    time = datetime.datetime.now().strftime("%b %d %H:%M:%S")

    # Correct password is "secret123"
    if password == "secret123":
        result = "Accepted password"
    else:
        result = "Failed password"

    # Write to auth.log
    log_line = f"{time} server sshd: {result} for {username} from {ip}\n"
    with open("auth.log", "a") as f:
        f.write(log_line)

    if result == "Accepted password":
        return "<h3>✅ Login Successful!</h3>"
    else:
        return "<h3>❌ Wrong password. Try again.</h3>"

app.run(host="0.0.0.0", port=5000)