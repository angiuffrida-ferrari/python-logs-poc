import logging
from flask import Flask, jsonify

from loggingfw import CustomLogFW

app = Flask(__name__)
app.config['SECRET_KEY'] = 'plantsarecool1234'

log_fw = CustomLogFW(service_name="app-service", instance_id="0")
handler = log_fw.setup_logging()
logging.getLogger().addHandler(handler)

@app.route('/')
def home():
    logging.info("Home endpoint accessed")
    print("Home endpoint accessed")
    return jsonify({"message": "Flask app is running", "status": "healthy"})

@app.route('/transaction')
def transaction():
    logging.info("Transaction processed successfully")
    print("Transaction processed successfully")
    return jsonify({"message": "Transaction processed", "status": "success"})

@app.route('/error')
def error():
    logging.error("Connection timeout in database")
    print("Connection timeout in database")
    return jsonify({"message": "Error simulated", "status": "error"}), 500

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)