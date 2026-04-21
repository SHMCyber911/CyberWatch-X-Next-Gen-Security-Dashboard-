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


@app.get("/")
def home():
    return {"status": "CyberWatch-X Pro 🔥"}


@app.post("/logs")
async def add_log(data: Log):
    status = ai.predict(data.count)

    log_entry = {
        "ip": data.ip,
        "count": data.count,
        "status": status
    }

    logs.append(log_entry)

    # 🚀 broadcast live
    await broadcast(log_entry)

    return log_entry


@app.get("/logs")
def get_logs():
    return logs


# ⚡ WebSocket LIVE STREAM
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    clients.append(websocket)

    try:
        while True:
            await asyncio.sleep(1)
    except:
        clients.remove(websocket)


# 🚨 broadcast function
async def broadcast(msg):
    for client in clients:
        try:
            await client.send_json(msg)
        except:
            pass