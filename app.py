
import os
import time
import logging
import psutil

from flask import Flask, jsonify, request, g
from monitor import get_system_metrics

# Create Flask application
app = Flask(__name__)

# Create logs directory if it doesn't exist
os.makedirs("logs", exist_ok=True)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("logs/app.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("linux-monitor")

# Log when a request arrives
@app.before_request
def log_request_start():

    g.start_time = time.time()

    request_data = request.get_json(silent=True)

    if request_data:

        safe_data = request_data.copy()

        if "password" in safe_data:
            safe_data["password"] = "********"

        logger.info(
            "Request Body: %s",
            safe_data
        )


# Log after a request is completed
@app.after_request
def log_request_end(response):

    duration = (time.time() - g.start_time) * 1000

    response_body = response.get_data(as_text=True)

    logger.info("Response Body: %s", response_body)

    logger.info(
        "%s %s | Status: %s | Response: %.2f ms | IP: %s",
        request.method,
        request.path,
        response.status_code,
        duration,
        request.remote_addr
    )

    return response


# Home route
@app.route("/")
def home():
    return "Linux System Monitor is running!"


# System metrics API
@app.route("/metrics")
def metrics():
    data = get_system_metrics()
    return jsonify(data)


# Processes API
@app.route("/processes")
def processes():

    process_list = []

    for process in psutil.process_iter(
        ["pid", "name", "memory_percent"]
    ):
        try:
            process_list.append(process.info)

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    process_list.sort(
        key=lambda p: p["memory_percent"] or 0,
        reverse=True
    )

    return jsonify(process_list[:10]) 

# Test API for receiving student details

@app.route("/api/student", methods=["POST"])
def create_student():

    data = request.get_json()

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    return jsonify({
        "message": "Student details received successfully",
        "name": name,
        "email": email,
        "status": "success"
    }), 200

# Start Flask server
if __name__ == "__main__":
    logger.info("Linux Monitor server starting...")
    app.run(host="0.0.0.0", port=5000, debug=False)
