from fastapi import FastAPI, WebSocket
from pydantic import BaseModel
from backend.ai_engine import AIEngine
import asyncio

app = FastAPI()
ai = AIEngine()

logs = []
clients = []

class Log(BaseModel):
    ip: str
    count: int


# 🌐 Root endpoint (يحل 404)
@app.get("/")
def home():
    return {
        "status": "CyberWatch-X Running 🔥",
        "endpoints": ["/logs", "/ws"]
    }


# 📡 Receive logs + AI analysis
@app.post("/logs")
async def add_log(data: Log):
    status = ai.predict(data.count)

    log_entry = {
        "ip": data.ip,
        "count": data.count,
        "status": status
    }

    logs.append(log_entry)

    await broadcast(log_entry)
    return log_entry


# 📜 Get all logs
@app.get("/logs")
def get_logs():
    return logs


# ⚡ WebSocket (Live stream)
@app.websocket("/ws")
async def ws(websocket: WebSocket):
    await websocket.accept()
    clients.append(websocket)

    try:
        while True:
            await asyncio.sleep(1)
    except:
        clients.remove(websocket)


# 🚨 Broadcast to all clients
async def broadcast(msg):
    for c in clients:
        try:
            await c.send_json(msg)
        except:
            pass