# My First End-to-End ML Deployment: Docker Hub to AWS EC2

> A hands-on deployment of my Student Placement Prediction application
> using Docker, Docker Hub, and AWS EC2 --- including the setup
> challenges, troubleshooting, and lessons learned.

## Project Overview

I successfully deployed my **Student Placement Prediction**
machine-learning web application to an AWS EC2 instance using a Docker
image published on Docker Hub.

The goal was to practise a real deployment workflow: package the
application locally, publish the image to a container registry,
provision a cloud server, pull the image onto that server, run the
container, and verify that the live application and prediction
functionality work.

**Temporary live URL during verification:** <http://13.203.156.196> (EC2 public IPv4; reachable only while the instance is running).
**Docker Hub image:**
`viveknilapalle/student-placement-prediction:v1.0.0`

## Technology Stack

-   **Application:** Python-based Student Placement Prediction web
    application
-   **Machine learning:** scikit-learn (the saved model was matched with
    scikit-learn 1.7.2)
-   **Application server:** Gunicorn
-   **Containerization:** Docker
-   **Image registry:** Docker Hub
-   **Cloud hosting:** AWS EC2
-   **Server OS:** Ubuntu 26.04, 64-bit AMD64
-   **EC2 instance:** `t3.small` (2 vCPU, 2 GiB RAM)
-   **Storage:** 20 GiB General Purpose SSD (gp3)
-   **Region:** AWS Asia Pacific (Mumbai), `ap-south-1`

## 1. Preparing the Application for Deployment

Before publishing the image, I added a production-oriented Docker setup
to the project.

### Dockerfile

The Dockerfile was configured to:

-   Run the application with **Gunicorn** instead of the development
    server.
-   Listen on container port **8000**.
-   Run the application as a **non-root user**.
-   Provide a production-oriented container startup.

### .dockerignore

I added a `.dockerignore` file to keep unnecessary development files out
of the image, including datasets and Jupyter notebooks. This helps avoid
shipping files that the running application does not need.

### Python dependencies

I updated `requirements.txt` to:

-   Correct a `matplotlib` package-name typo.
-   Include Gunicorn.
-   Pin scikit-learn to **1.7.2**, matching the version used for the
    saved model.

### Local testing

The Docker image built successfully. Before publishing it, I tested the
application locally, including:

-   Loading the home page.
-   Sending a prediction request.

The resulting local image was:

``` text
student-placement-prediction:local
```

Its reported local size was approximately **822 MB** (with approximately
**188 MB** shown as the compressed/shared size in the local image
listing).

## 2. Publishing the Image to Docker Hub

I logged in to Docker Hub from Git Bash using:

``` bash
docker login
```

Docker authenticated using the existing account credentials.

I created a Docker Hub repository named:

``` text
student-placement-prediction
```

Then I tagged the local image with my Docker Hub namespace and a
versioned tag:

``` bash
docker tag student-placement-prediction:local \
  viveknilapalle/student-placement-prediction:v1.0.0
```

I published it with:

``` bash
docker push viveknilapalle/student-placement-prediction:v1.0.0
```

Using an explicit version tag makes the deployed image identifiable and
provides a basis for publishing later versions.

## 3. Provisioning the AWS EC2 Instance

I created one EC2 instance for the deployment.

  Setting             Configuration
  ------------------- -------------------------------------
  Instance name       Student Placement Prediction server
  Region              Mumbai (`ap-south-1`)
  Availability Zone   `ap-south-1b`
  AMI                 Ubuntu 26.04, AMD64
  Instance type       `t3.small`
  vCPU                2
  Memory              2 GiB
  Root storage        20 GiB gp3
  File systems        None

I was using an **AWS Educate** account, so I considered the available
student-account resources while selecting the instance. The instance
type and storage should not be assumed to be free: AWS Educate
permissions, credits, and allowances depend on the account.

### Network access

The application was exposed through HTTP on port **80**. SSH access was
used for administration. The security group needs inbound rules for:

-   SSH (TCP 22), restricted to my IP address.
-   HTTP (TCP 80), available to the intended application visitors.

The application itself listens on port 8000 inside the container. Docker
publishes it on the EC2 host's port 80.

## 4. Connecting to EC2 Through SSH

After the instance reached the running state and its status checks
passed, I connected from Git Bash using the SSH client command provided
by AWS.

The command followed this pattern:

``` bash
ssh -i "path-to-key.pem" \
  ubuntu@<EC2-public-DNS>
```

### Issue: SSH could not find the PEM key

My first connection attempt returned:

``` text
Warning: Identity file student-placement-server.pem not accessible:
No such file or directory.

Permission denied (publickey).
```

The key file was not located at the path supplied to SSH. I
moved/renamed the key and initially had confusion because the visible
filename appeared as `.pem`.

I checked the actual file location and used the correct path. I also set
restrictive key permissions:

``` bash
chmod 400 .pem
```

After correcting the key path, SSH connected successfully and I reached
the Ubuntu shell.

**Lesson:** The `-i` argument must point to the actual private-key file.
The PEM file must be kept private and should never be committed to a
repository or shared publicly.

## 5. Installing Docker on Ubuntu

On the EC2 server, I updated the package index and installed the
prerequisites:

``` bash
sudo apt update
sudo apt upgrade -y
sudo apt install -y ca-certificates curl
```

I added Docker's official Ubuntu package repository and installed Docker
Engine and its related plugins:

``` bash
sudo install -m 0755 -d /etc/apt/keyrings

sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg \
  -o /etc/apt/keyrings/docker.asc

sudo chmod a+r /etc/apt/keyrings/docker.asc
```

``` bash
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu \
  $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}") stable" | \
  sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
```

``` bash
sudo apt update

sudo apt install -y docker-ce docker-ce-cli containerd.io \
  docker-buildx-plugin docker-compose-plugin
```

I enabled Docker and configured my Ubuntu user to run Docker commands
without prefixing each command with `sudo`:

``` bash
sudo systemctl start docker
sudo systemctl enable docker
sudo usermod -aG docker "$USER"
newgrp docker
```

I verified the installation with:

``` bash
docker --version
docker run hello-world
```

The Docker test completed successfully.

## 6. Pulling the Image onto EC2

Once Docker was installed, I pulled the published image from Docker Hub:

``` bash
docker pull viveknilapalle/student-placement-prediction:v1.0.0
```

This demonstrated the separation between building an image on a
development machine, publishing it to a registry, and retrieving it on a
deployment server.

## 7. Running the Application Container

I started the application in detached mode and mapped EC2 host port 80
to container port 8000:

``` bash
docker run -d \
  --name student-placement-prediction \
  --restart unless-stopped \
  -p 80:8000 \
  viveknilapalle/student-placement-prediction:v1.0.0
```

The important options were:

  -----------------------------------------------------------------------
  Option                              Purpose
  ----------------------------------- -----------------------------------
  `-d`                                Run the container in the background

  `--name`                            Assign a convenient container name

  `--restart unless-stopped`          Restart the container after a
                                      restart unless manually stopped

  `-p 80:8000`                        Map host port 80 to container port
                                      8000
  -----------------------------------------------------------------------

The intended traffic flow was:

``` text
Browser
  |
  | HTTP :80
  v
EC2 public IPv4 address
  |
  | Docker port mapping: 80 -> 8000
  v
Container
  |
  | Gunicorn :8000
  v
Python web application
  |
  v
Saved ML model -> Prediction response
```

## 8. Troubleshooting the First Deployment

The first browser attempt to open the EC2 public IP resulted in:

``` text
ERR_CONNECTION_TIMED_OUT
```

Rather than immediately rebuilding the image or recreating the instance,
I inspected the running container and tested the application from inside
EC2.

### 8.1 Inspecting the container logs

I ran:

``` bash
docker logs student-placement-prediction
```

Gunicorn reported that it had started and was listening on:

``` text
http://0.0.0.0:8000
```

However, the logs also contained messages such as:

``` text
[CRITICAL] WORKER TIMEOUT
[ERROR] Worker was sent SIGKILL! Perhaps out of memory?
```

This raised the possibility of memory pressure, slow initialization, or
slow request handling. The logs alone did not establish the exact cause.

### 8.2 Checking memory usage

I checked the server's memory:

``` bash
free -h
```

At the time of inspection, the output showed approximately:

  Memory metric     Observed value
  --------------- ----------------
  Total RAM                1.9 GiB
  Used                     687 MiB
  Free                     154 MiB
  Available                1.2 GiB
  Swap                         0 B

I also checked container resource usage:

``` bash
docker stats --no-stream
```

The container was using approximately **229 MiB** of memory at that
moment.

These readings did not indicate that the container was currently
exhausting its memory, although they do not rule out earlier transient
memory pressure.

### 8.3 Checking the application directly

I first tested the container's internal application port from the EC2
host:

``` bash
curl -v --max-time 20 http://localhost:8000/
```

This returned connection refused. That was expected with the chosen
Docker mapping: port 8000 was exposed inside the container, while the
host port was configured as 80.

I then tested the host's published port:

``` bash
curl -v --max-time 20 http://localhost/
```

This returned:

``` text
HTTP/1.1 200 OK
Server: gunicorn
```

The response included the Student Placement Prediction home-page HTML.
This confirmed that the application was responding through the host's
port 80.

### 8.4 Verifying Docker port mapping

I inspected the container's published ports:

``` bash
docker inspect student-placement-prediction \
  --format='{{json .NetworkSettings.Ports}}'
```

The result confirmed that container port `8000/tcp` was published on
host port `80` for IPv4 and IPv6.

I also checked the kernel logs for out-of-memory events:

``` bash
sudo dmesg -T | grep -i -E \
  'oom|killed process|out of memory' | tail -20
```

No matching OOM messages were returned by this check.

### 8.5 Final verification from the browser

After checking the application response and the Docker port mapping, I
opened the EC2 public IPv4 address in my browser.

The application home page loaded successfully, and I tested the
prediction form. **The prediction functionality also worked on the
deployed EC2 application.**

This was the key confirmation that the deployment was working end to
end.

## 9. Final Deployment Result

**Deployment status: Successful**

-   Docker image built locally.
-   Image published to Docker Hub.
-   AWS EC2 instance launched.
-   SSH access established.
-   Docker Engine installed and verified.
-   Image pulled onto EC2.
-   Container started with a persistent restart policy.
-   Gunicorn served the application on container port 8000.
-   Docker exposed the application through EC2 port 80.
-   Home page returned HTTP 200.
-   Prediction functionality was tested successfully from the browser.

**Temporary URL used for final verification:** <http://13.203.156.196>

**Published image:**

``` text
viveknilapalle/student-placement-prediction:v1.0.0
```

## 10. What I Learned

This first deployment helped me understand more than just the Docker
commands.

1.  **Container image publishing:** How to tag a local image and push it
    to Docker Hub so it can be pulled on another machine.
2.  **Cloud provisioning:** How to choose an EC2 AMI, instance type,
    storage, key pair, and network configuration.
3.  **SSH access:** How a PEM private key is used to authenticate to a
    remote Linux server.
4.  **Docker on Linux:** How to install Docker Engine and run containers
    on an Ubuntu server.
5.  **Port mapping:** Why the application port inside a container and
    the public host port can be different.
6.  **Application diagnostics:** How to use container logs, resource
    statistics, `curl`, and Docker inspection commands to investigate
    deployment problems.
7.  **Troubleshooting method:** How testing from inside the server can
    separate application/container issues from external network-access
    issues.
8.  **ML deployment:** How a saved machine-learning model can be served
    through a web application running inside a Docker container on a
    cloud VM.

## 11. Possible Next Improvements

This was a successful first deployment, but it is not yet a complete
production-grade hosting setup. Improvements I would explore next
include:

-   Investigate the Gunicorn worker timeouts and tune the worker count
    and timeout based on application behaviour and memory usage.
-   Add a container health check and application-level health endpoint.
-   Configure a domain name and HTTPS using a reverse proxy and TLS
    certificate.
-   Review logging, monitoring, and resource usage over time.
-   Automate image publishing and deployment using GitHub Actions.
-   Practise versioned releases and rollback to a previous Docker image.
-   Review AWS Educate credits and stop or terminate resources when they
    are not needed.

## Closing Note

This was my first end-to-end deployment of a machine-learning
application using Docker and AWS EC2. I encountered issues with SSH key
paths, initial browser connectivity, port mapping assumptions, and
Gunicorn worker timeouts. Working through these issues helped me
understand how the different parts of a deployment fit together.

The most valuable part was not simply getting the application online; it
was learning how to inspect logs, test services locally on the server,
verify port mappings, and narrow down problems systematically.

The application was live on AWS EC2 during verification, and its
prediction functionality was tested successfully. The EC2 public IPv4
address is temporary and should not be treated as a permanent demo URL.
