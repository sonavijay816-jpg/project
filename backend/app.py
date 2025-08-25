from flask import Flask, render_template, request, redirect, url_for
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__, template_folder="../frontend", static_folder="../frontend/static", static_url_path="/static")

# Email Configuration
EMAIL_ADDRESS = "sonavijay816@gmail.com"       # Your Gmail
EMAIL_PASSWORD = "zsjc omkk esmg ekyw"         # App Password (not your real Gmail password!)
@app.route('/')
def home():
    return render_template("index.html")

@app.route('/about.html')
def about():
    return render_template('about.html')

@app.route('/services.html')
def services():
    return render_template('services.html')

@app.route('/contact.html')
def contact():
    return render_template('contact.html')

@app.route('/contact_submit', methods=["GET", "POST"])
def contact_submit():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]

        # Create email content
        subject = f"New Lead from {name}"
        body = f"Name: {name}\nEmail: {email}\nMessage:\n{message}"

        msg = MIMEMultipart()
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = EMAIL_ADDRESS   # Send to yourself
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "plain"))

        try:
            # Connect to Gmail SMTP server
            with smtplib.SMTP("smtp.gmail.com", 587) as server:
                server.starttls()
                server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
                server.send_message(msg)
            
            print("✅ Email sent successfully")
        except Exception as e:
            print("❌ Error sending email:", e)

        return redirect(url_for("thank_you"))

    return render_template("contact.html")

@app.route('/thank-you')
def thank_you():
    return "<h2>✅ Thank you! I’ll get back to you soon.</h2>"

if __name__ == "__main__":
    app.run(debug=True)
