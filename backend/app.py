from flask import Flask
from flask_cors import CORS

# ✅ IMPORT ROUTES (from routes folder)
from routes.stats import stats_bp
from routes.services import services_bp

# ✅ IMPORT MONITORING
from services.monitor import start_monitoring

# ✅ ENV SUPPORT
from dotenv import load_dotenv
import os

load_dotenv()

PORT = int(os.getenv("PORT", 8000))
HOST = os.getenv("HOST", "0.0.0.0")

# =========================
# APP INIT
# =========================
app = Flask(__name__)
CORS(app)

# =========================
# REGISTER ROUTES
# =========================
app.register_blueprint(stats_bp)
app.register_blueprint(services_bp)

# =========================
# RUN SERVER
# =========================
if __name__ == "__main__":
    print(f"🚀 Starting Backend on {HOST}:{PORT}")

    start_monitoring()   # background monitoring thread

    app.run(host=HOST, port=PORT, debug=False, use_reloader=False)