from flask import Flask, jsonify
import socket

app = Flask(__name__)

books = [
    {"id": 1, "title": "Docker Fundamentals"},
    {"id": 2, "title": "Kubernetes Basics"},
    {"id": 3, "title": "DevOps and GitOps"}
]

@app.route("/")
def home():
    return jsonify({
        "application": "Book API",
        "student_id": "J.DS26E003",
        "version": "v1",
        "hostname": socket.gethostname()
    })

@app.route("/books")
def get_books():
    return jsonify(books)

@app.route("/health")
def health():
    return jsonify({"status": "OK"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
