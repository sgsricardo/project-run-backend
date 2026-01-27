from fastapi import FastAPI, WebSocket

app = FastAPI()

@app.get("/ping")
def ping():
    return {"ping": True}

@app.websocket("/ws/run")
async def ws_run(ws: WebSocket):
    await ws.accept()
    await ws.send_text("ok websocket")
    await ws.close()
