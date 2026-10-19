# APEXE

- NOT - a - PROJECT
- -this-is-to-access-the-element-from-every-node-
- python3 -m pip install fastapi uvicorn psutil requests --break-system-packages

docker build -f Dockerfile.testserver -t primary-server .
docker build -f Dockerfile.testserver -t primary-server2 . at port 9992
docker build -f Dockerfile.testsender -t primary-sender .
docker build -f Dockerfile.testsender -t primar-sender2 . at port 9992

echo "$DISPLAY"
xhost +local:docker
docker run -it \
   --name primary-sender \
   --network primaryapexnetwork \
   --device=/dev/video0:/dev/video0 \
   --group-add "$(getent group video | cut -d: -f3)" \
 --restart unless-stopped primary-sender

docker run -d --name primary-server --network test-apex-network -p 9990:9990 --restart unless-stopped primary-server

sudo apt update
sudo apt install gnome-terminal
