
from flask import Flask
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize Flask application
app = Flask(__name__)

# Load secret key from environment
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "development-key")


@app.route("/")
def home():
    return """
    <h1 style="color: blue;">Welcome to DataPilot</h1>
    <p>Your AI-powered data analysis agent is under development.</p>
    <p>Application Status: Running</p>
    """


if __name__ == "__main__":
    app.run(debug=True)
