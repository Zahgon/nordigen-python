import os
from uuid import uuid4

from dotenv import load_dotenv
from flask import Flask, jsonify, redirect, render_template, session, url_for

from nordigen import NordigenClient

app = Flask(__name__)
# set Flask secret key
app.config["SECRET_KEY"] = os.urandom(24)

COUNTRY = "LV"
REDIRECT_URI = "http://127.0.0.1:5000/results"

# Load secrets from .env file
load_dotenv()

# Init Nordigen client pass secret_id and secret_key generated from OB portal
# In this example we will load secrets from .env file
client = NordigenClient(
    secret_id=os.getenv("SECRET_ID"),
    secret_key=os.getenv("SECRET_KEY")
)

# Generate access & refresh token
client.generate_token()


@app.route("/", methods=["GET"])
def home():
    # Get list of institutions
    pass


@app.route("/agreements/<institution_id>", methods=["GET"])
def agreements(institution_id):

    pass


@app.route("/results", methods=["GET"])
def results():

    pass


if __name__ == "__main__":
    app.run(debug=True)
