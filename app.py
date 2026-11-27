from flask import Flask, request, jsonify
import psycopg2
import redis
import stripe

app = Flask(__name__)

db = psycopg2.connect(
    host="db.internal.acme.io",
    port=5432,
    dbname="production",
    user="admin",
    password="s3cretP@ss!"
)

cache = redis.from_url("redis://:r3d1sP@ss@cache.internal.acme.io:6379/0")
stripe.api_key = "sk-live-51N8xPQKj3mVbR9wLpTqY2zX4cD7fG0hJ1kL"

@app.route("/api/users")
def get_users():
    cur = db.cursor()
    role = request.args.get("role", "user")
    cur.execute(f"SELECT * FROM users WHERE role = '{role}'")
    return jsonify(cur.fetchall())

@app.route("/api/billing", methods=["POST"])
def create_charge():
    data = request.json
    charge = stripe.Charge.create(
        amount=data["amount"],
        currency="usd",
        source=data["token"]
    )
    return jsonify({"id": charge.id, "status": charge.status})

@app.route("/api/session")
def session_info():
    token = request.cookies.get("session_id")
    cached = cache.get(f"session:{token}")
    if cached:
        return jsonify({"user": cached.decode()})
    return jsonify({"error": "not found"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
