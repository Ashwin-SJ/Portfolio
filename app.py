from flask import Flask, render_template, send_from_directory, request, redirect, url_for, flash
import smtplib
import os
from dotenv import load_dotenv
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from threading import Thread

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "a_strong_default_secret_key")

# Email configuration
EMAIL_HOST = os.getenv("EMAIL_HOST")
EMAIL_PORT = int(os.getenv("EMAIL_PORT", 587))
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")
RECIPIENT_EMAIL = os.getenv("RECIPIENT_EMAIL", EMAIL_USER)  # Default to self

# Routes
@app.route("/")
def home():
    return render_template(
        "index.html",
        linkedin_url=os.getenv("LINKEDIN_URL"),
        github_url=os.getenv("GITHUB_URL"),
        project1_url=os.getenv("PROJECT1_URL"),
        project2_url=os.getenv("PROJECT2_URL"),
        project3_url=os.getenv("PROJECT3_URL"),
        contact_number=os.getenv("CONTACT_NUMBER", "N/A")
    )

@app.route("/download_cv")
def download_cv():
    try:
        return send_from_directory("static/assets", "Ashwin_CV.pdf", as_attachment=True)
    except FileNotFoundError:
        flash("CV file not found!", "error")
        return redirect(url_for("home"))

# Function to send email asynchronously
def send_email_async(msg):
    try:
        with smtplib.SMTP(EMAIL_HOST, EMAIL_PORT) as server:
            server.starttls()
            server.login(EMAIL_USER, EMAIL_PASS)
            server.send_message(msg)
    except Exception as e:
        print(f"SMTP Error: {e}")

@app.route("/send_message", methods=["POST"])
def send_message():
    name = request.form.get("name")
    email = request.form.get("email")
    subject = request.form.get("subject", "Portfolio Contact Form")
    message_content = request.form.get("message")

    if not (name and email and message_content):
        flash("Please fill in all fields!", "error")
        return redirect(url_for("home"))

    msg = MIMEMultipart()
    msg['From'] = EMAIL_USER
    msg['To'] = RECIPIENT_EMAIL
    msg['Subject'] = f"{subject} from {name} ({email})"
    msg.attach(MIMEText(f"Sender Name: {name}\nSender Email: {email}\n\nMessage:\n{message_content}", 'plain'))

    # Send email in a separate thread
    Thread(target=send_email_async, args=(msg,)).start()

    flash("Message sent successfully!", "success")
    return redirect(url_for("home"))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))  # Render sets PORT automatically
    app.run(host="0.0.0.0", port=port, debug=True)
