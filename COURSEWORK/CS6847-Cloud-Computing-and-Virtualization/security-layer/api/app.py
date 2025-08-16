from flask import Flask, jsonify, request
import os, time, jwt

SECRET = os.getenv("JWT_SECRET","devsecret")
app = Flask(__name__)

@app.get("/ping")
def ping():
    return jsonify(ok=True, ts=time.time())

@app.get("/secure")
def secure():
    auth = request.headers.get("Authorization","")
    if not auth.startswith("Bearer "):
        return jsonify(error="missing token"), 401
    token = auth.split(" ",1)[1]
    try:
        payload = jwt.decode(token, SECRET, algorithms=["HS256"])
    except Exception as e:
        return jsonify(error="invalid token"), 401
    return jsonify(ok=True, sub=payload.get("sub"), ts=time.time())

@app.get("/token")
def token():
    payload = {"sub":"demo-user","iat":int(time.time())}
    t = jwt.encode(payload, SECRET, algorithm="HS256")
    return jsonify(token=t)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
