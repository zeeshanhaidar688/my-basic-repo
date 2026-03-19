import os
from flask import Flask, request
from twilio.request_validator import RequestValidator
import psycopg2
from dotenv import load_dotenv


load_dotenv()
app = Flask(__name__)
validator = RequestValidator(os.getenv("TWILIO_AUTH"))


@app.route("/whatsapp", methods=["POST"])
def whatsapp():
    if not validator.validate(request.url, request.form, request.headers.get("X-Twilio-Signature", "")):
        return "bad_sig", 403
    msg = request.form["Body"]
    # store in DB
    conn = psycopg2.connect(os.getenv("DATABASE_URL"))
    cur = conn.cursor()
    cur.execute("INSERT INTO orders(txt) VALUES(%s)", (msg,))
    conn.commit(); conn.close()
    return "OK", 200
