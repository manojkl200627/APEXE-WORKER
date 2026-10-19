
import cv2
import socketio
import time

# Change this to the IP of the machine running your Socket.IO server
SERVER_URL = "http://primary-test-server:9990"

sio = socketio.Client(
    reconnection=True,
    reconnection_attempts=0,
    reconnection_delay=1
)


# ---------------- SOCKET.IO EVENTS ----------------

@sio.event
def connect():
    print("[SOCKET] Connected to server")


@sio.event
def disconnect():
    print("[SOCKET] Disconnected from server")


@sio.on("snapshot_result")
def on_snapshot_result(data):
    print("[AI RESULT]", data)


@sio.on("run_container")
def on_run_container(data):
    print("[MASTER COMMAND]", data)

    # Example command:
    # {"container": "work2", "action": "run"}
    # Handle the command here if needed.


@sio.on("server_message")
def on_server_message(data):
    print("[SERVER MESSAGE]", data)


# ---------------- CONNECTION ----------------

def connect_socket():
    try:
        if not sio.connected:
            sio.connect(SERVER_URL, wait_timeout=5)

        return True

    except Exception as error:
        print(f"[SOCKET] Connection failed: {error}")
        return False


# ---------------- SNAPSHOT SENDER ----------------

def send_snapshot(frame):
    if not sio.connected:
        print("[SOCKET] Not connected; snapshot not sent")
        return

    success, encoded = cv2.imencode(
        ".jpg",
        frame,
        [cv2.IMWRITE_JPEG_QUALITY, 80]
    )

    if not success:
        print("[ERROR] Could not encode snapshot")
        return

    try:
        sio.emit("snapshot_frame", encoded.tobytes())
        print("[SOCKET] Snapshot sent")

    except Exception as error:
        print(f"[SOCKET] Send failed: {error}")


def send_FRAME(frame):
    if not sio.connected:
        print("[SOCKET] Not connected; snapshot not sent")
        return

    success, encoded = cv2.imencode(
        ".jpg",
        frame,
        [cv2.IMWRITE_JPEG_QUALITY, 80]
    )

    if not success:
        print("[ERROR] Could not encode snapshot")
        return

    try:
        sio.emit("frame_recieve", encoded.tobytes())
        print("[SOCKET] Snapshot sent")

    except Exception as error:
        print(f"[SOCKET] Send failed: {error}")


# ---------------- CAMERA LOOP ----------------

def main():
    connect_socket()

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("[ERROR] Camera unavailable")

        if sio.connected:
            sio.disconnect()

        return

    print("\nAPEX Edge Camera")
    print("H = Capture and send snapshot")
    print("Q = Quit\n")

    try:
        while True:
            success, frame = camera.read()

            if not success:
                print("[ERROR] Could not read frame")
                time.sleep(0.1)
                continue

            cv2.imshow("APEX Edge Camera", frame)
            framee = frame.copy()
            send_FRAME(framee)
            key = cv2.waitKey(1) & 0xFF

            if key == ord("h"):
                snapshot = frame.copy()
                send_snapshot(snapshot)

            elif key == ord("q"):
                break

    finally:
        camera.release()
        cv2.destroyAllWindows()

        if sio.connected:
            sio.disconnect()


if __name__ == "__main__":
    main()
