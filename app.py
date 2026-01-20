from flask import Flask, render_template, request
import os
import re
from topsis.topsis import topsis
import smtplib
from email.message import EmailMessage

app = Flask(__name__, template_folder=os.path.join(os.getcwd(), "templates"))


UPLOAD_FOLDER = "uploads"
RESULT_FOLDER = "results"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)

EMAIL_REGEX = r"^[\w\.-]+@[\w\.-]+\.\w+$"

# ---------- Email Sender ----------
def send_email(receiver, attachment_path):
    msg = EmailMessage()
    msg["Subject"] = "TOPSIS Result File"
    msg["From"] = "your_gmail@gmail.com"   # change later
    msg["To"] = receiver
    msg.set_content("Please find attached the TOPSIS result file.")

    with open(attachment_path, "rb") as f:
        msg.add_attachment(
            f.read(),
            maintype="application",
            subtype="octet-stream",
            filename=os.path.basename(attachment_path)
        )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login("your_gmail@gmail.com", "your_app_password")
        server.send_message(msg)

# ---------- Routes ----------
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files.get("file")
        weights = request.form.get("weights")
        impacts = request.form.get("impacts")
        email = request.form.get("email")

        # Validation
        if not file or not weights or not impacts or not email:
            return "All fields are required"

        if not re.match(EMAIL_REGEX, email):
            return "Invalid email format"

        if len(weights.split(",")) != len(impacts.split(",")):
            return "Number of weights and impacts must be equal"

        input_path = os.path.join(UPLOAD_FOLDER, file.filename)
        output_path = os.path.join(RESULT_FOLDER, "topsis_result.csv")

        file.save(input_path)

        try:
            topsis(input_path, weights, impacts, output_path)
            send_email(email, output_path)
        except Exception as e:
            return f"Error occurred: {str(e)}"

        return render_template("success.html")

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
