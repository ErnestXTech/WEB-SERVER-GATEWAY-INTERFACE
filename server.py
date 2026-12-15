from flask_app import app
from waitress import serve
from logging_middleware import LoggingMiddleware

application = LoggingMiddleware(app)

if __name__ == "__main__":
    print("Server running on http://127.0.0.1:5000")
    serve(application, host="127.0.0.1", port=5000, threads=4)
