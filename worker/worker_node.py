from fastapi import FastAPI
import psutil
import time
import threading
import uvicorn
import requests
import subprocess
import json
import os
import socketio
import asyncio





app = FastAPI(title="Apex-Edge Worker")

sio = socketio.AsyncServer(
    async_mode="asgi",
    cors_allowed_origins="*"
)

app_sio = socketio.ASGIApp(sio, other_asgi_app=app)













@sio.event
async def connect(sid, environ, auth=None):
    print(f"Client connected: {sid}")



@sio.event
async def disconnect(sid, reason=None):
    print(f"Client disconnected: {sid}")

















MASTER_IP = "10.231.30.241"
MASTER_PORT = 4220


worker_status = {
    "node": "Agent-Leo",
    "cpu": 0,
    "ram": 0,
    "temperature": 0,
    "workload": "LOW",
    "health": "HEALTHY"
}










PRIMARY_WORK = []
PROXY_WORK = []
STOPED_WORKS = []











# async def track_proxy_work():
#     while True:
#         successrate = len(PROXY_WORK) != 0

#         payload = {
#             "success": successrate,
#             "dataa": PROXY_WORK
#         }

#         try:
#             await sio.emit("proxyworkdetected", payload)
#             print("\n\nSconning proxy Sent:", payload)
#         except Exception as e:
#             print("\n[SOCKET.IO] Emit error:", e)

#         await asyncio.sleep(2)







        



    









# def open_docker_terminal(title, command):
#     subprocess.Popen([
#         "gnome-terminal",
#         "--title", title,
#         "--",
#         "bash", "-lc",
#         f'{command}; echo; '
#         'echo "Command finished. Press Enter to close."; '
#         'read'
#     ])






@app.get("/getprimarywork")
def getprimarywork():
    return {"primary_work":PRIMARY_WORK}



@app.get("/getproxywork")
def getsubwork():
    if len(PROXY_WORK) == 0:
        return {"busy": False}

    return {"busy": True}










def open_docker_terminal(title, command):
    env = os.environ.copy()

    for key in (
        "GTK_PATH",
        "GIO_MODULE_DIR",
        "LD_LIBRARY_PATH",
        "LD_PRELOAD",
    ):
        env.pop(key, None)

    shell_script = (
        f"{command}\n"
        'status=$?\n'
        'echo "Command finished with exit code: $status"\n'
        'read -r -p "Press Enter to close..."'
    )

    return subprocess.Popen(
        [
            "/usr/bin/gnome-terminal",
            "--window",
            f"--title={title}",
               "--",
            "bash",
            "-lc",
            shell_script,
        ],
        env=env,
        start_new_session=True,
    )



@app.get("/assignprimary/type/{typework}/ip/{ipaddress}")
def assignprimary(typework : str,ipaddress : str):
    if(len(PRIMARY_WORK) != 0):
        return {f"status":"already working","working":{PRIMARY_WORK}}
    try:

        if(typework=="security-camera"):

            urlIp = f"http://{ipaddress}:8880"
            serviceA = "model-one-server"
            serviceB = "model-one-primary-camera"
            serviceC = "model-one-primary-analyzer"

            # docker_commond_null = (
            #         "echo \"$DISPLAY\"; "
            #         "xhost +local:docker; "
            # )

            docker_command1 = (
                        f"docker run --name  {serviceA} "
                        "-p 8880:8880 "
                        "--restart unless-stopped "
                        f"{serviceA} "
                    )
            docker_command2 = (
                        "docker run -it "
                        f"--name {serviceB} "
                        f"-e SERVER={urlIp} "
                        "--device=/dev/video0:/dev/video0 "
                        "--restart unless-stopped "
                        f"{serviceB} "
            )
            docker_command3 = (
                "docker run -it "
                f"--name {serviceC} "
                f"-e SERVER={urlIp} "
                "-v $(pwd)/snapshots:/app/snapshots "
                f"--restart unless-stopped {serviceC} "
            )
            # subprocess.Popen([
            #                     "gnome-terminal",
            #                     "--title=start-up",
            #                                  "--",
            #                                 "bash", "-lc",
            #                                 docker_commond_null + "; echo 'Container command finished'; exec bash"
            #                             ])
            open_docker_terminal(
                "security-camera model-one-server",
                    docker_command1
            )

            time.sleep(5)

            open_docker_terminal(
                "security-camera model-one-primary-camera",
                docker_command2
            )

            time.sleep(5)

            open_docker_terminal(
            "security-camera model-one-primary-analyzer",
            docker_command3
            )

            PRIMARY_WORK.append({"typework":typework,"ip":ipaddress})


            return { "status": "success",
                     "message": "Terminal opened and Docker command launched",
                     "PRIMARY_WORK": PRIMARY_WORK}
            
        elif(typework=="security-class"):

            urlIp = f"http://{ipaddress}:7770"
            serviceA = "model-two-primary-server"
            serviceB = "model-two-primary-camera"
            serviceC = "model-two-primary-analyzer"

            # docker_commond_null = (
            #         "echo \"$DISPLAY\"; "
            #         "xhost +local:docker; "
            # )

            docker_command1 = (
                        f"docker run --name  {serviceA} "
                        "-p 7770:7770 "
                        "--restart unless-stopped "
                        f"{serviceA} "
                    )
            docker_command2 = (
                        "docker run -it "
                        f"--name {serviceB} "
                        f"-e SERVER={urlIp} "
                        "--device=/dev/video0:/dev/video0 "
                        "--restart unless-stopped "
                        f"{serviceB} "
            )
            docker_command3 = (
                "docker run -it "
                f"--name {serviceC} "
                f"-e SERVER={urlIp} "
                f"--restart unless-stopped {serviceC} "
            )
            # subprocess.Popen([
            #                     "gnome-terminal",
            #                     "--title=start-up",
            #                                  "--",
            #                                 "bash", "-lc",
            #                                 docker_commond_null + "; echo 'Container command finished'; exec bash"
            #                             ])
            open_docker_terminal(
                "security-camera model-one-server",
                    docker_command1
            )

            time.sleep(5)

            open_docker_terminal(
                "security-camera model-one-primary-camera",
                docker_command2
            )

            time.sleep(5)

            open_docker_terminal(
            "security-camera model-one-primary-analyzer",
            docker_command3
            )

            PRIMARY_WORK.append({"typework":typework,"ip":ipaddress})


            return { "status": "success",
                     "message": "Terminal opened and Docker command launched",
                     "PRIMARY_WORK": PRIMARY_WORK}
        elif(typework=="security-bank"):
        
                    urlIp = f"http://{ipaddress}:6660"
                    serviceA = "model-three-primary-server"
                    serviceB = "model-three-primary-camera"
                    serviceC = "model-three-primary-analyzer"
        
                    # docker_commond_null = (
                    #         "echo \"$DISPLAY\"; "
                    #         "xhost +local:docker; "
                    # )
        
                    docker_command1 = (
                                f"docker run --name  {serviceA} "
                                "-p 6660:6660 "
                                "--restart unless-stopped "
                                f"{serviceA} "
                            )
                    docker_command2 = (
                                "docker run -it "
                                f"--name {serviceB} "
                                f"-e SERVER={urlIp} "
                                "--device=/dev/video0:/dev/video0 "
                                "--restart unless-stopped "
                                f"{serviceB} "
                    )
                    docker_command3 = (
                        "docker run -it "
                        f"--name {serviceC} "
                        f"-e SERVER={urlIp} "
                        f"--restart unless-stopped {serviceC} "
                    )
                    # subprocess.Popen([
                    #                     "gnome-terminal",
                    #                     "--title=start-up",
                    #                                  "--",
                    #                                 "bash", "-lc",
                    #                                 docker_commond_null + "; echo 'Container command finished'; exec bash"
                    #                             ])
                    open_docker_terminal(
                        "security-camera model-one-server",
                            docker_command1
                    )
        
                    time.sleep(5)
        
                    open_docker_terminal(
                        "security-camera model-one-primary-camera",
                        docker_command2
                    )
        
                    time.sleep(5)
        
                    open_docker_terminal(
                    "security-camera model-one-primary-analyzer",
                    docker_command3
                    )
        
                    PRIMARY_WORK.append({"typework":typework,"ip":ipaddress})
        
        
                    return { "status": "success",
                             "message": "Terminal opened and Docker command launched",
                             "PRIMARY_WORK": PRIMARY_WORK}
                
        else:
            return {"status":"fail","reason":"not is list"}    

    except Exception as e:
        return {"error": str(e)}



















######################################################################################








@app.get("/assignsubwork/type/{subwork}/ip/{ipadd}")
def assignsubwork(subwork : str ,ipadd :str):
    if(len(PROXY_WORK)>0):
        return {f"status":"already working","working":{PROXY_WORK}}

    
    if(subwork == "security-camera"):
        urlIp = f"http://{ipadd}:8880"
        servixM = "model-one-proxy-one-analyzer"

        docker_command3 = (
                        "docker run -it "
                        f"--name {servixM} "
                        f"-e SERVER={urlIp} "
                        "-v $(pwd)/snapshots:/app/snapshots "
                        f"--restart unless-stopped {servixM} "
                    )
        open_docker_terminal(
                    "security-camera model-one-proxy-analyzer",
                    docker_command3
                    )
        
        PROXY_WORK.append({"typework":subwork,"ip":ipadd})

                    
        return { "status": "success",
                                "message": "Terminal opened and Docker command launched",
                                "PROXY_WORK": PROXY_WORK}

    elif(subwork == "security-class"):
        urlIp = f"http://{ipadd}:7770"
        servixM = "model-two-proxy-one-analyzer"
        
        docker_command3 = (
                                "docker run -it "
                                f"--name {servixM} "
                                f"-e SERVER={urlIp} "
                                f"--restart unless-stopped {servixM} "
                            )
        open_docker_terminal(
                            "security-class model-two-proxy-analyzer",
                            docker_command3
                            )
                
        PROXY_WORK.append({"typework":subwork,"ip":ipadd})
        
                            
        return { "status": "success",
                                        "message": "Terminal opened and Docker command launched",
                                        "PROXY_WORK": PROXY_WORK}
    elif(subwork == "security-bank"):
            urlIp = f"http://{ipadd}:6660"
            servixM = "model-three-proxy-one-analyzer"
            
            docker_command3 = (
                                    "docker run -it "
                                    f"--name {servixM} "
                                    f"-e SERVER={urlIp} "
                                    f"--restart unless-stopped {servixM} "
                                )
            open_docker_terminal(
                                "security-bank model-three-proxy-analyzer",
                                docker_command3
                                )
                    
            PROXY_WORK.append({"typework":subwork,"ip":ipadd})
            
                                
            return { "status": "success",
                                            "message": "Terminal opened and Docker command launched",
                                            "PROXY_WORK": PROXY_WORK}

    else:
        return {"status":"fail","reason":"not is list"}





@app.get("/stopwork/typ/{worktyp}")
def stopdocker(worktyp :str):
    if(worktyp=="security-camera"):
        serviceA = "model-one-server"
        serviceB = "model-one-primary-camera"
        serviceC = "model-one-primary-analyzer"

        docker_command1 = (
                                f"docker stop {serviceA} "
                            )
        docker_command2 = (
                                       f"docker stop {serviceB} "
                                   )
        docker_command3 = (
                                        f"docker stop {serviceC} "
                                    )

        open_docker_terminal(
                        " stop security-camera model-one-server",
                            docker_command1
                    )
        
        
        
        open_docker_terminal(
                        " stop security-camera model-one-primary-camera",
                        docker_command2
                    )
        
                    
        
        open_docker_terminal(
                    "s stop ecurity-camera model-one-primary-analyzer",
                    docker_command3
                    )
        
        STOPED_WORKS.append({"typework":worktyp})

        return {"success":True,"STOPED_WORKS":STOPED_WORKS}





@app.get("/stopemergency/typ/{worktyp}")
def stopforcedocker(worktyp :str):
    if(worktyp=="security-camera"):
        serviceC = "model-one-primary-analyzer"

        docker_command3 = (
                                        f"docker stop {serviceC} "
                                    )
       
                   
       
        open_docker_terminal(
                    " stop security-camera model-one-primary-analyzer",
                    docker_command3
                    )
       
        STOPED_WORKS.append({"typework":worktyp})

        return {"success":True}


















@app.get("/terminate/typ/{worktyp}")
def terminatedocker(worktyp: str):

    if worktyp == "security-camera":
        containers = [
            "model-one-server",
            "model-one-primary-camera",
            "model-one-primary-analyzer"
        ]
    elif worktyp == "security-class":
        containers = [
            "model-two-primary-server",
            "model-two-primary-analyzer",
            "model-two-primary-camera"
        ]
    elif worktyp == "security-bank":
        containers = [
            "model-three-primary-server",
            "model-three-primary-analyzer",
            "model-three-primary-camera"
        ]
    else:
        raise HTTPException(
            status_code=400,
            detail=f"Unknown work type: {worktyp}"
        )

    results = []

    try:
        for container in containers:

            result = subprocess.run(
                ["docker", "rm", "-f", container],
                capture_output=True,
                text=True,
                timeout=15
            )

            print(f"Container: {container}")
            print("Output:", result.stdout)
            print("Error:", result.stderr)

            if result.returncode != 0:
                # Treat an already-removed container as success.
                if "No such container" in result.stderr:
                    results.append({
                        "container": container,
                        "status": "already removed"
                    })
                    continue

                raise Exception(result.stderr)

            results.append({
                "container": container,
                "status": "terminated"
            })

        # Remove matching entries safely
        PRIMARY_WORK[:] = [
            item for item in PRIMARY_WORK
            if item.get("typework") != worktyp
        ]

        return {
            "success": True,
            "TERMINATED_WORKS": True,
            "results": results
        }

    except Exception as e:
        print("TERMINATION ERROR:", str(e))
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )












































































def get_temperature():
    try:
        with open("/sys/class/thermal/thermal_zone0/temp", "r") as f:
            return int(f.read().strip()) / 1000
    except Exception:
        return None


def determine_workload(cpu, ram, temperature):
    if cpu >= 85 or ram >= 85 or (temperature is not None and temperature >= 75):
        return "HIGH"

    if cpu >= 60 or ram >= 60 or (temperature is not None and temperature >= 65):
        return "MEDIUM"

    return "LOW"


def monitor_resources():
    while True:
        # cpu = psutil.cpu_percent(interval=1)
        cpu = 80
        ram = psutil.virtual_memory().percent
        temperature = get_temperature()

        workload = determine_workload(
            cpu,
            ram,
            temperature
        )

        health = "HEALTHY"

        if cpu >= 90 or ram >= 90 or (
            temperature is not None and temperature >= 80
        ):
            health = "CRITICAL"

        elif cpu >= 75 or ram >= 75 or (
            temperature is not None and temperature >= 70
        ):
            health = "WARNING"

        worker_status["cpu"] = cpu
        worker_status["ram"] = ram
        worker_status["temperature"] = temperature
        worker_status["workload"] = workload
        worker_status["health"] = health

        print(
            f"[TELEMETRY] "
            f"CPU={cpu:.1f}% | "
            f"RAM={ram:.1f}% | "
            f"TEMP={temperature}°C | "
            f"WORKLOAD={workload} | "
            f"HEALTH={health}"
        )

        time.sleep(2)

















def send_telemetry():

    while True:

        try:
            response = requests.post(
                f"http://{MASTER_IP}:{MASTER_PORT}/telemetry",
                json=worker_status,
                timeout=3
            )

            if response.ok:
                print("[MASTER] Telemetry sent successfully")
            else:
                print(
                    f"[MASTER] Telemetry rejected: "
                    f"{response.status_code}"
                )

        except requests.RequestException as e:
            print(f"[MASTER] Connection failed")

        time.sleep(2)










async def track_proxy_work():
    while True:

        successrate = len(PROXY_WORK) != 0

        payload = {
            "success": successrate,
            "node": worker_status["node"],
            "primary_work":PRIMARY_WORK,
            "proxy_detected": successrate,
            "data": PROXY_WORK if successrate else []
        }

        try:
            await sio.emit("proxyworkdetected", payload)

            print("\n======= PROXY WORK STATUS =======")
            print(payload)

        except Exception as e:
            print("[SOCKET.IO] Emit error:", e)

        await asyncio.sleep(2)

def send_proxy_work():

    while True:
        
        try:
            payload = {
    "primary_rate": len(PRIMARY_WORK) != 0,
    "node": worker_status["node"],
    "proxy_detected": len(PROXY_WORK) > 0,
    "data": PROXY_WORK.copy(),
    "primary_data": PRIMARY_WORK.copy()
}

            response = requests.post(
                f"http://{MASTER_IP}:{MASTER_PORT}/proxywork",
                json=payload,
                timeout=3
            )

            if response.ok:
                print("[MASTER] Proxy work sent successfully")
            else:
                print(
                    f"[MASTER] Proxy work rejected: "
                    f"{response.status_code}"
                )

        except requests.RequestException:
            print("[MASTER] Proxy connection failed")

        time.sleep(1)





@app.get("/runningContainers")
def getcontainers():
    try:
        result = subprocess.run(
            ["docker", "ps", "--format", "{{json .}}"],
            capture_output=True,
            text=True,
            check=True,
            timeout=10
        )

        containers = []

        for line in result.stdout.splitlines():
            if line.strip():
                container = json.loads(line)
                containers.append(container["Names"])

        return {"containers": containers}

    except subprocess.CalledProcessError as e:
        return {
            "error": "Docker command failed",
            "details": e.stderr
        }

    except FileNotFoundError:
        return {"error": "Docker CLI was not found"}

    except subprocess.TimeoutExpired:
        return {"error": "Docker command timed out"}



@app.get("/getprimarywork")
def getprimarywork():
    return {"working":PRIMARY_WORK}

@app.get("/getsubwork")
def getsubwork():
    return {"working":PROXY_WORK}





@app.get("/")
def root():
    return {
        "system": "Apex-Edge",
        "role": "worker",
        "status": "online"
    }


@app.get("/health")
def health():
    return worker_status


@app.get("/telemetry")
def telemetry():
    return worker_status






@app.on_event("startup")
async def startup_event():
    print("[STARTUP] Apex-Edge Worker started")

    # threading.Thread(
    #     target=monitor_resources,
    #     daemon=True
    # ).start()

    # threading.Thread(
    #     target=send_telemetry,
    #     daemon=True
    # ).start()

    asyncio.create_task(track_proxy_work())




if __name__ == "__main__":

    monitor_thread = threading.Thread(
        target=monitor_resources,
        daemon=True
    )

    telemetry_thread = threading.Thread(
        target=send_telemetry,
        daemon=True
    )

    proxy_thread = threading.Thread(
        target=send_proxy_work,
        daemon=True
    )

    monitor_thread.start()
    telemetry_thread.start()
    proxy_thread.start()
    uvicorn.run(
        app_sio,
        host="0.0.0.0",
        port=5000
    )
