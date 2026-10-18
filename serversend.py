# from fastapi import FastAPI
# import uvicorn

# app = FastAPI()

# @app.get("/")
# def home():
#     return {"message": "FastAPI is running"}

# @app.get("/health")
# def health():
#     return {"status": "healthy"}

# if __name__ == "__main__":
#     uvicorn.run(app, host="0.0.0.0", port=9990)




import socketio
import uvicorn
from fastapi import FastAPI

# FastAPI HTTP application
api = FastAPI(title="APEX Edge Server")

# Socket.IO server
sio = socketio.AsyncServer(
    async_mode="asgi",
    cors_allowed_origins="*",
)

@api.get("/")
async def home():
    return {"message": "APEX Edge server running"}

@api.get("/health")
async def health():
    return {"status": "healthy"}

@sio.event
async def connect(sid, environ, auth=None):
    print(f"[SOCKET] Client connected: {sid}")
    await sio.emit(
        "server_message",
        {"message": "Connected to APEX Edge"},
        to=sid,
    )

@sio.event
async def disconnect(sid, reason=None):
    print(f"[SOCKET] Client disconnected: {sid}")

@sio.on("snapshot_frame")
async def receive_snapshot(sid, data):
    print(f"[SOCKET] snapshot_frame received from {sid}")
    await sio.emit("snapshot_frame", data, skip_sid=sid)

@sio.on("frame_recieve")
async def receive_frame(sid, data):
    print(f"[SOCKET] frame_recieve received from {sid}")
    await sio.emit("frame_recieve", data, skip_sid=sid)

@sio.on("snapshot_result")
async def receive_result(sid, data):
    await sio.emit("snapshot_result", data, skip_sid=sid)

@sio.on("run_container")
async def receive_command(sid, data):
    await sio.emit("run_container", data, skip_sid=sid)

# IMPORTANT: wrap FastAPI with Socket.IO
app = socketio.ASGIApp(
    sio,
    other_asgi_app=api,
)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9990)
