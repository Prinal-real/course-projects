from flask import Flask, jsonify, request
import os, time, json
import redis

app = Flask(__name__)
r = redis.Redis(host=os.getenv("REDIS_HOST","redis"), port=int(os.getenv("REDIS_PORT","6379")), decode_responses=True)

@app.get("/ping")
def ping():
    return jsonify(ok=True, ts=time.time())

@app.post("/incr")
def incr():
    key = request.json.get("key","counter")
    val = r.incr(key)
    return jsonify(key=key, value=val)

@app.get("/get/<key>")
def get(key):
    return jsonify(key=key, value=r.get(key))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
