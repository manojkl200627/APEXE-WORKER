# APEXE
* NOT - a - PROJECT 
* -this-is-to-access-the-element-from-every-node-
* python3 -m pip install fastapi uvicorn psutil requests --break-system-packages


docker build -f Dockerfile.testserver -t primary-test-server .
docker build -f Dockerfile.testserver -t work-proxy-primary-test-server .
docker build -f Dockerfile.testsender -t primary-test-sender .
docker build -f Dockerfile.testsender -t work-proxy-primary-test-sender .