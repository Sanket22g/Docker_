# Docker Multi-Container Application - Complete Guide

## 📋 Table of Contents
1. [Project Overview](#project-overview)
2. [What is Docker?](#what-is-docker)
3. [How Docker Works](#how-docker-works)
4. [What is Docker Compose?](#what-is-docker-compose)
5. [Project Architecture](#project-architecture)
6. [Step-by-Step Implementation](#step-by-step-implementation)
7. [Commands Reference](#commands-reference)
8. [Expected Outputs](#expected-outputs)
9. [Interview Questions & Answers](#interview-questions--answers)
10. [Troubleshooting](#troubleshooting)

---

## 🎯 Project Overview

This project demonstrates a **microservices architecture** using Docker and Docker Compose. It consists of:
- **Backend Service**: FastAPI application that calculates the square of a number
- **Frontend Service**: Streamlit application providing a user interface
- **Docker Compose**: Orchestrates both services with networking

**What We Built:**
- A REST API backend that exposes endpoints to calculate squares
- A web-based frontend for user interaction
- Containerized both applications for consistency across environments
- Set up inter-container communication using Docker networks

---

## 🐳 What is Docker?

**Docker** is a platform that enables developers to package applications and their dependencies into lightweight, portable containers.

### Key Concepts:

1. **Container**: A lightweight, standalone, executable package that includes everything needed to run a piece of software (code, runtime, system tools, libraries, settings).

2. **Image**: A read-only template with instructions for creating a Docker container. Think of it as a "snapshot" or "blueprint" of your application.

3. **Dockerfile**: A text file containing instructions to build a Docker image.

4. **Registry**: A storage and distribution system for Docker images (e.g., Docker Hub).

### Why Use Docker?

✅ **Consistency**: "Works on my machine" problem solved  
✅ **Isolation**: Each container runs independently  
✅ **Portability**: Run anywhere (dev, staging, production)  
✅ **Efficiency**: Lightweight compared to VMs  
✅ **Scalability**: Easy to scale up/down  

---

## ⚙️ How Docker Works

### Docker Architecture:

```
┌─────────────────────────────────────────┐
│         Docker Client (CLI)             │
│    (docker build, docker run, etc.)     │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│         Docker Daemon (dockerd)         │
│  - Manages containers, images, networks │
│  - Handles build, run, distribute       │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│         Container Runtime               │
│  - containerd                           │
│  - Executes containers                  │
└─────────────────────────────────────────┘
```

### Container vs Virtual Machine:

**Virtual Machine:**
```
┌─────────────────────────────────┐
│     App A    │    App B         │
│   Bins/Libs  │   Bins/Libs      │
├──────────────┼──────────────────┤
│   Guest OS   │   Guest OS       │
├──────────────┴──────────────────┤
│         Hypervisor              │
├─────────────────────────────────┤
│         Host OS                 │
├─────────────────────────────────┤
│      Infrastructure             │
└─────────────────────────────────┘
```

**Docker Container:**
```
┌─────────────────────────────────┐
│   App A    │    App B           │
│  Bins/Libs │   Bins/Libs        │
├────────────┴────────────────────┤
│      Docker Engine              │
├─────────────────────────────────┤
│         Host OS                 │
├─────────────────────────────────┤
│      Infrastructure             │
└─────────────────────────────────┘
```

### Docker Workflow:

1. **Write Dockerfile** → Define your application environment
2. **Build Image** → `docker build` creates an image from Dockerfile
3. **Run Container** → `docker run` creates a running container from the image
4. **Push to Registry** → `docker push` uploads image to Docker Hub
5. **Pull & Deploy** → Others can `docker pull` and run your image

---

## 🔗 What is Docker Compose?

**Docker Compose** is a tool for defining and running multi-container Docker applications.

### Why Docker Compose?

Instead of running multiple `docker run` commands, you define all services in a single `docker-compose.yaml` file.

### Key Features:

- **Multi-Container Management**: Start/stop all services with one command
- **Service Dependencies**: Control startup order (`depends_on`)
- **Networking**: Automatic network creation for service communication
- **Environment Variables**: Centralized configuration
- **Volume Management**: Persist data across container restarts

### Docker Compose Workflow:

```
docker-compose.yaml
       │
       ▼
docker-compose up
       │
       ├─→ Build/Pull Images
       ├─→ Create Network
       ├─→ Create Volumes
       └─→ Start Containers
```

### Common Docker Compose Commands:

```bash
docker-compose up       # Start all services
docker-compose down     # Stop and remove all services
docker-compose ps       # List running services
docker-compose logs     # View service logs
docker-compose build    # Build/rebuild services
docker-compose restart  # Restart services
```

---

## 🏗️ Project Architecture

### Directory Structure:

```
Docker_/
├── README.md
├── inf0.txt
└── my-app/
    ├── docker-compose.yaml      # Orchestrates both services
    ├── backend/
    │   ├── Dockerfile           # Backend container definition
    │   ├── main.py              # FastAPI application
    │   └── requirements.txt     # Python dependencies
    └── frontend/
        ├── Dockerfile           # Frontend container definition
        ├── app.py               # Streamlit application
        └── requirements.txt     # Python dependencies
```

### Service Communication:

```
┌─────────────────┐         ┌─────────────────┐
│   Frontend      │         │    Backend      │
│  (Streamlit)    │         │   (FastAPI)     │
│  Container      │◄───────►│   Container     │
│  Port: 8501     │  HTTP   │   Port: 8000    │
└─────────────────┘         └─────────────────┘
        │                           │
        └───────────┬───────────────┘
                    │
            ┌───────▼────────┐
            │ myapp-network  │
            │  (Bridge)      │
            └────────────────┘
```

### How It Works:

1. **Frontend** makes HTTP POST request to `http://backend:8000/square`
2. **Docker DNS** resolves `backend` to the backend container's IP
3. **Backend** processes the request and returns the squared result
4. **Frontend** displays the result to the user

---

## 📝 Step-by-Step Implementation

### Step 1: Project Setup

**What we did:** Created project structure and application files.

```bash
# Create project directory
mkdir Docker_
cd Docker_

# Create application structure
mkdir my-app
cd my-app
mkdir backend frontend
```

### Step 2: Backend Development (FastAPI)

**What we did:** Created a REST API that calculates squares.

**File: `backend/main.py`**
```python
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Enable CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class NumberRequest(BaseModel):
    number: int = Field(..., description="The number to be squared", example=5)

@app.get("/")
def hello_world():
    return {"message": "Hello, World!"}

@app.post("/square")
def square_num(response: NumberRequest):
    try:
        ans = response.number ** 2
        return JSONResponse(content={"result": ans})
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
```

**File: `backend/requirements.txt`**
```
FastAPI
uvicorn
pydantic
httpx
```

### Step 3: Backend Dockerfile

**What we did:** Created a Docker image definition for the backend.

**File: `backend/Dockerfile`**
```dockerfile
# Base image with Python 3.10
FROM python:3.10-slim

# Set working directory inside container
WORKDIR /app

# Copy requirements first (Docker layer caching)
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port 8000 for the API
EXPOSE 8000

# Command to run the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
```

**Dockerfile Explanation:**

- `FROM`: Base image (Python 3.10 slim version for smaller size)
- `WORKDIR`: Sets the working directory inside the container
- `COPY requirements.txt`: Copies dependencies file first (layer caching optimization)
- `RUN pip install`: Installs Python packages
- `COPY . .`: Copies all application files
- `EXPOSE 8000`: Documents which port the container listens on
- `CMD`: Command executed when container starts

### Step 4: Frontend Development (Streamlit)

**What we did:** Created a web UI to interact with the backend API.

**File: `frontend/app.py`**
```python
import streamlit as st
import requests

# Backend URL (using Docker service name)
url = "http://backend:8000/square"

def get_square(number):
    try:
        response = requests.post(url, json={"number": number})
        if response.status_code == 200:
            return response.json().get("result")
        else:
            st.error(f"Error: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
        return None

def main():
    st.title("Get Square of a Number")
    number = st.number_input("Enter a number", value=0, step=1)
    if st.button("Get Square"):
        result = get_square(number)
        if result is not None:
            st.success(f"The square of {number} is {result}")

if __name__ == "__main__":
    main()
```

**File: `frontend/requirements.txt`**
```
streamlit==1.52.2
requests==2.32.5
```

### Step 5: Frontend Dockerfile

**What we did:** Created a Docker image definition for the frontend.

**File: `frontend/Dockerfile`**
```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Step 6: Docker Compose Configuration

**What we did:** Orchestrated both services with Docker Compose.

**File: `docker-compose.yaml`**
```yaml
version: '3.8'

services:
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    container_name: backend
    ports:
      - "8000:8000"  # Host:Container port mapping
    networks:
      - myapp-network
  
  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    container_name: frontend
    ports:
      - "8501:8501"
    depends_on:
      - backend  # Start backend first
    networks:
      - myapp-network

networks:
  myapp-network:
    driver: bridge  # Default network driver
```

**Docker Compose Explanation:**

- `version`: Compose file format version
- `services`: Defines all containers to run
- `build`: Build image from Dockerfile in specified context
- `container_name`: Custom name for the container
- `ports`: Map host port to container port (HOST:CONTAINER)
- `depends_on`: Ensures backend starts before frontend
- `networks`: Custom network for inter-service communication
- `driver: bridge`: Network type (isolated bridge network)

---

## 💻 Commands Reference

### Building and Running

**Navigate to project directory:**
```bash
cd f:\Docker_\my-app
```

**Build images (without starting containers):**
```bash
docker-compose build
```

**Expected Output:**
```
[+] Building 45.2s (20/20) FINISHED
 => [backend internal] load build definition from Dockerfile
 => [backend] transferring dockerfile: 234B
 => [backend] resolving provenance for metadata file
 => [frontend internal] load build definition from Dockerfile
 => [frontend] transferring dockerfile: 246B
 => [backend internal] load .dockerignore
 => [frontend internal] load .dockerignore
 => [backend internal] load build context
 => [frontend internal] load build context
 => [backend] copying files
 => [frontend] copying files
 => CACHED [backend 1/5] FROM docker.io/library/python:3.10-slim
 => CACHED [frontend 1/5] FROM docker.io/library/python:3.10-slim
 => [backend 2/5] WORKDIR /app
 => [frontend 2/5] WORKDIR /app
 => [backend 3/5] COPY requirements.txt .
 => [frontend 3/5] COPY requirements.txt .
 => [backend 4/5] RUN pip install --no-cache-dir -r requirements.txt
 => [frontend 4/5] RUN pip install --no-cache-dir -r requirements.txt
 => [backend 5/5] COPY . .
 => [frontend 5/5] COPY . .
 => [backend] exporting to image
 => [frontend] exporting to image
Successfully built backend
Successfully built frontend
```

**Start all services:**
```bash
docker-compose up
```

**Expected Output:**
```
[+] Running 3/3
 ✔ Network myapp-network  Created
 ✔ Container backend      Created
 ✔ Container frontend     Created
Attaching to backend, frontend
backend  | INFO:     Will watch for changes in these directories: ['/app']
backend  | INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
backend  | INFO:     Started reloader process [1] using StatReload
backend  | INFO:     Started server process [8]
backend  | INFO:     Waiting for application startup.
backend  | INFO:     Application startup complete.
frontend |
frontend | Collecting usage statistics. To deactivate, set browser.gatherUsageStats to False.
frontend |
frontend |   You can now view your Streamlit app in your browser.
frontend |
frontend |   URL: http://0.0.0.0:8501
frontend |
```

**Start in detached mode (background):**
```bash
docker-compose up -d
```

**Expected Output:**
```
[+] Running 3/3
 ✔ Network myapp-network  Created
 ✔ Container backend      Started
 ✔ Container frontend     Started
```

**View running containers:**
```bash
docker-compose ps
```

**Expected Output:**
```
NAME       IMAGE              COMMAND                  SERVICE    CREATED         STATUS         PORTS
backend    my-app-backend     "uvicorn main:app --…"   backend    2 minutes ago   Up 2 minutes   0.0.0.0:8000->8000/tcp
frontend   my-app-frontend    "streamlit run app.p…"   frontend   2 minutes ago   Up 2 minutes   0.0.0.0:8501->8501/tcp
```

**View logs of all services:**
```bash
docker-compose logs
```

**View logs of specific service:**
```bash
docker-compose logs backend
docker-compose logs frontend
```

**Follow logs in real-time:**
```bash
docker-compose logs -f
```

**Stop all services (keeps containers):**
```bash
docker-compose stop
```

**Start stopped services:**
```bash
docker-compose start
```

**Stop and remove containers, networks:**
```bash
docker-compose down
```

**Expected Output:**
```
[+] Running 3/3
 ✔ Container frontend     Removed
 ✔ Container backend      Removed
 ✔ Network myapp-network  Removed
```

**Stop and remove everything including volumes:**
```bash
docker-compose down -v
```

**Rebuild and restart services:**
```bash
docker-compose up --build
```

### Docker Commands (Without Compose)

**List Docker images:**
```bash
docker images
```

**Expected Output:**
```
REPOSITORY        TAG       IMAGE ID       CREATED          SIZE
my-app-frontend   latest    abc123def456   10 minutes ago   523MB
my-app-backend    latest    def456ghi789   10 minutes ago   412MB
python            3.10-slim jkl012mno345   2 weeks ago      125MB
```

**List running containers:**
```bash
docker ps
```

**List all containers (including stopped):**
```bash
docker ps -a
```

**Stop a specific container:**
```bash
docker stop <container_id_or_name>
docker stop backend
```

**Remove a container:**
```bash
docker rm <container_id_or_name>
```

**Remove an image:**
```bash
docker rmi <image_id_or_name>
```

**View container logs:**
```bash
docker logs <container_id_or_name>
docker logs backend
docker logs -f frontend  # Follow logs
```

**Execute command inside running container:**
```bash
docker exec -it backend /bin/bash
```

**Inspect container details:**
```bash
docker inspect backend
```

**View container resource usage:**
```bash
docker stats
```

**Expected Output:**
```
CONTAINER ID   NAME       CPU %     MEM USAGE / LIMIT     MEM %     NET I/O           BLOCK I/O    PIDS
abc123def456   backend    0.15%     45.5MiB / 7.776GiB    0.57%     2.5kB / 1.8kB     0B / 0B      5
def456ghi789   frontend   0.25%     125.2MiB / 7.776GiB   1.57%     3.2kB / 2.1kB     0B / 0B      8
```

### Network Commands

**List Docker networks:**
```bash
docker network ls
```

**Expected Output:**
```
NETWORK ID     NAME              DRIVER    SCOPE
abc123def456   bridge            bridge    local
def456ghi789   host              host      local
ghi789jkl012   myapp-network     bridge    local
jkl012mno345   none              null      local
```

**Inspect network details:**
```bash
docker network inspect myapp-network
```

**Create a network:**
```bash
docker network create my-custom-network
```

**Connect container to network:**
```bash
docker network connect myapp-network <container_name>
```

### Volume Commands

**List volumes:**
```bash
docker volume ls
```

**Inspect volume:**
```bash
docker volume inspect <volume_name>
```

**Remove unused volumes:**
```bash
docker volume prune
```

### System Commands

**Remove all stopped containers:**
```bash
docker container prune
```

**Remove unused images:**
```bash
docker image prune
```

**Remove all unused objects (containers, networks, images, cache):**
```bash
docker system prune
```

**Remove everything including volumes:**
```bash
docker system prune -a --volumes
```

**View Docker disk usage:**
```bash
docker system df
```

**Expected Output:**
```
TYPE            TOTAL     ACTIVE    SIZE      RECLAIMABLE
Images          5         2         1.2GB     800MB (66%)
Containers      2         2         150MB     0B (0%)
Local Volumes   1         1         500MB     0B (0%)
Build Cache     0         0         0B        0B
```

---

## 📊 Expected Outputs

### Testing the Application

**Access Frontend:**
1. Open browser: `http://localhost:8501`
2. You should see the Streamlit interface with title "Get Square of a Number"

**Test the API:**

**Using curl:**
```bash
curl -X POST http://localhost:8000/square -H "Content-Type: application/json" -d "{\"number\": 5}"
```

**Expected Response:**
```json
{"result": 25}
```

**Using PowerShell:**
```powershell
Invoke-RestMethod -Uri http://localhost:8000/square -Method Post -Body '{"number":5}' -ContentType "application/json"
```

**Expected Response:**
```
result
------
    25
```

**Test Root Endpoint:**
```bash
curl http://localhost:8000/
```

**Expected Response:**
```json
{"message": "Hello, World!"}
```

### Frontend Testing Steps:

1. Enter number: `5`
2. Click "Get Square" button
3. Expected output: "The square of 5 is 25" (in green success box)

### Verifying Container Communication:

**Check backend from frontend container:**
```bash
docker exec -it frontend /bin/bash
ping backend
```

**Expected Output:**
```
PING backend (172.18.0.2): 56 data bytes
64 bytes from 172.18.0.2: icmp_seq=0 ttl=64 time=0.123 ms
64 bytes from 172.18.0.2: icmp_seq=1 ttl=64 time=0.098 ms
```

---

## 🎓 Interview Questions & Answers

### Basic Docker Questions

**Q1: What is Docker and why do we use it?**

**A:** Docker is a containerization platform that packages an application and all its dependencies together in the form of containers. This ensures that the application works seamlessly in any environment.

**Benefits:**
- Consistency across environments (dev, staging, production)
- Isolation from other applications
- Fast deployment and scaling
- Efficient resource utilization
- Version control for infrastructure

---

**Q2: What is the difference between a Docker Image and a Docker Container?**

**A:**
- **Image**: A read-only template containing application code, libraries, dependencies, and configuration files. It's like a snapshot or class in OOP.
- **Container**: A running instance of an image. Multiple containers can run from the same image. It's like an object instantiated from a class.

Example:
```bash
docker build -t myapp .     # Creates an image
docker run myapp            # Creates a container from the image
```

---

**Q3: What is a Dockerfile and what are its main instructions?**

**A:** A Dockerfile is a text file containing instructions to build a Docker image.

**Main Instructions:**
- `FROM`: Specifies base image
- `WORKDIR`: Sets working directory
- `COPY/ADD`: Copies files into the image
- `RUN`: Executes commands during build
- `EXPOSE`: Documents ports the container listens on
- `CMD`: Default command to run when container starts
- `ENTRYPOINT`: Configures container as an executable
- `ENV`: Sets environment variables
- `ARG`: Defines build-time variables

---

**Q4: What is the difference between CMD and ENTRYPOINT?**

**A:**
- `CMD`: Provides default commands/parameters that can be overridden when running container
- `ENTRYPOINT`: Configures container as an executable; parameters can be added but command cannot be overridden easily

Example:
```dockerfile
# CMD - can be overridden
CMD ["python", "app.py"]
# Override: docker run myapp python test.py

# ENTRYPOINT - cannot be overridden easily
ENTRYPOINT ["python", "app.py"]
# Can only add args: docker run myapp --debug
```

---

**Q5: What is the difference between COPY and ADD in Dockerfile?**

**A:**
- `COPY`: Simply copies files/directories from source to destination
- `ADD`: Same as COPY but with extra features:
  - Can extract tar files automatically
  - Can download files from URLs

**Best Practice:** Use `COPY` unless you specifically need ADD's features.

```dockerfile
COPY requirements.txt .           # Preferred
ADD myarchive.tar.gz /app/        # Auto-extracts
ADD http://example.com/file.txt . # Downloads (not recommended)
```

---

**Q6: Explain Docker layers and layer caching.**

**A:** Each instruction in a Dockerfile creates a new layer. Docker caches these layers to speed up subsequent builds.

**How it works:**
1. Each RUN, COPY, ADD instruction creates a new layer
2. Layers are cached and reused if nothing changes
3. If a layer changes, all subsequent layers are rebuilt

**Best Practice:**
```dockerfile
# Good - Copy requirements first (changes less often)
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .  # Copy code (changes frequently)

# Bad - If code changes, dependencies reinstall
COPY . .
RUN pip install -r requirements.txt
```

---

**Q7: What are Docker volumes and why do we use them?**

**A:** Volumes are the preferred mechanism for persisting data generated by and used by Docker containers.

**Types:**
1. **Named Volumes**: Managed by Docker
2. **Bind Mounts**: Link to specific host path
3. **tmpfs Mounts**: Stored in host memory only

**Use Cases:**
- Database data persistence
- Application logs
- Shared data between containers
- Configuration files

```bash
docker run -v mydata:/app/data myapp        # Named volume
docker run -v /host/path:/container/path    # Bind mount
```

---

### Docker Compose Questions

**Q8: What is Docker Compose and when should you use it?**

**A:** Docker Compose is a tool for defining and running multi-container Docker applications using a YAML file.

**Use Cases:**
- Development environments with multiple services
- Microservices architecture
- Applications requiring databases, caching, message queues
- Testing multi-container setups

**Benefits:**
- Single command to start/stop all services
- Automatic network creation for inter-service communication
- Easy environment configuration
- Version control for entire application stack

---

**Q9: Explain the 'depends_on' directive in Docker Compose.**

**A:** `depends_on` defines service startup order and dependencies.

**Example from our project:**
```yaml
frontend:
  depends_on:
    - backend
```

**What it does:**
- Starts backend before frontend
- Does NOT wait for backend to be "ready", only for container to start

**Important Note:** `depends_on` doesn't wait for service readiness. For that, use health checks or wait scripts.

**With Health Check:**
```yaml
backend:
  healthcheck:
    test: ["CMD", "curl", "-f", "http://localhost:8000/"]
    interval: 10s
    timeout: 5s
    retries: 3

frontend:
  depends_on:
    backend:
      condition: service_healthy
```

---

**Q10: What Docker networks are and how services communicate?**

**A:** Docker networks allow containers to communicate with each other securely.

**Network Types:**
1. **Bridge (default)**: Isolated network on single host
2. **Host**: Container uses host network directly
3. **None**: No networking
4. **Overlay**: Multi-host communication (Docker Swarm)

**In our project:**
```yaml
networks:
  myapp-network:
    driver: bridge
```

**Service Communication:**
- Services use service names as hostnames
- Frontend calls `http://backend:8000` (not localhost)
- Docker's internal DNS resolves service names to container IPs

---

**Q11: How to expose ports in Docker?**

**A:**

**In Dockerfile:**
```dockerfile
EXPOSE 8000  # Documents port (metadata only)
```

**In docker-compose.yaml:**
```yaml
ports:
  - "8000:8000"  # HOST:CONTAINER
```

**Port Mapping Examples:**
```yaml
"8080:80"     # Host port 8080 → Container port 80
"3000:3000"   # Same port on both sides
"127.0.0.1:8000:8000"  # Bind to localhost only
```

**Important:**
- `EXPOSE` is documentation; doesn't actually publish ports
- `-p` flag or `ports` in compose actually publishes ports
- Can map different host port to container port

---

### Advanced Docker Questions

**Q12: What is a multi-stage build and why use it?**

**A:** Multi-stage builds allow you to use multiple FROM statements in a Dockerfile, reducing final image size.

**Example:**
```dockerfile
# Stage 1: Build
FROM node:16 AS builder
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

# Stage 2: Production
FROM nginx:alpine
COPY --from=builder /app/build /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

**Benefits:**
- Smaller production images
- Separate build and runtime dependencies
- Better security (no build tools in production)

---

**Q13: How do you debug a running container?**

**A:**

**1. View Logs:**
```bash
docker logs container_name
docker logs -f container_name  # Follow
docker logs --tail 100 container_name  # Last 100 lines
```

**2. Execute Shell:**
```bash
docker exec -it container_name /bin/bash
docker exec -it container_name /bin/sh  # If bash not available
```

**3. Inspect Container:**
```bash
docker inspect container_name
```

**4. Check Resource Usage:**
```bash
docker stats container_name
```

**5. Check Processes:**
```bash
docker top container_name
```

---

**Q14: What is the difference between 'docker-compose up' and 'docker-compose start'?**

**A:**

**`docker-compose up`:**
- Creates networks and volumes
- Builds images if needed
- Creates AND starts containers
- Can recreate containers if config changed
- Use for first-time setup

**`docker-compose start`:**
- Only starts existing stopped containers
- Does NOT create containers
- Does NOT build images
- Use to restart previously stopped services

**Workflow:**
```bash
docker-compose up       # Initial setup
docker-compose stop     # Stop services
docker-compose start    # Restart services
docker-compose down     # Remove everything
```

---

**Q15: How to scale services in Docker Compose?**

**A:**

```bash
# Scale frontend to 3 instances
docker-compose up --scale frontend=3

# Scale multiple services
docker-compose up --scale backend=2 --scale frontend=3
```

**Important:** Cannot scale services with `container_name` defined (must remove it).

**Load Balancing:**
For production, use:
- Docker Swarm
- Kubernetes
- External load balancer (Nginx, HAProxy)

---

**Q16: What are Docker best practices?**

**A:**

**1. Image Optimization:**
- Use specific version tags (not `latest`)
- Use slim/alpine base images
- Minimize layers (combine RUN commands)
- Use multi-stage builds
- Use .dockerignore file

**2. Security:**
- Don't run as root (use USER directive)
- Scan images for vulnerabilities
- Don't store secrets in images
- Use trusted base images
- Keep images updated

**3. Build Optimization:**
- Order instructions by change frequency
- Copy dependency files first
- Use layer caching effectively
- Clean up in same layer (RUN apt-get update && install && clean)

**4. Configuration:**
- Use environment variables
- Don't hardcode configuration
- Use secrets management
- Document exposed ports

**Example .dockerignore:**
```
__pycache__
*.pyc
*.pyo
.git
.gitignore
.dockerignore
.env
node_modules
*.md
```

---

**Q17: How to troubleshoot container networking issues?**

**A:**

**1. Check Container IP:**
```bash
docker inspect -f '{{range.NetworkSettings.Networks}}{{.IPAddress}}{{end}}' container_name
```

**2. Test Connectivity:**
```bash
docker exec -it frontend ping backend
docker exec -it frontend curl http://backend:8000
```

**3. Verify Network:**
```bash
docker network ls
docker network inspect myapp-network
```

**4. Check Port Bindings:**
```bash
docker port container_name
```

**5. Check Firewall/Port Conflicts:**
```bash
netstat -ano | findstr :8000  # Windows
```

**Common Issues:**
- Service name typo (use exact name from docker-compose.yaml)
- Containers on different networks
- Port conflicts on host
- Firewall blocking ports

---

**Q18: What happens during 'docker-compose up'?**

**A:**

**Step-by-Step Process:**

1. **Parse Configuration**: Read docker-compose.yaml
2. **Create Network**: Create custom network (myapp-network)
3. **Build/Pull Images**: Build images from Dockerfiles or pull from registry
4. **Create Volumes**: Create any defined volumes
5. **Create Containers**: Create containers for each service
6. **Start Containers**: Start containers respecting depends_on order
7. **Attach Output**: Stream logs to console (unless -d flag)

**What Docker Compose Does Automatically:**
- Creates a default network for the project
- Adds all services to that network
- Enables DNS resolution between services
- Prefixes containers with project name
- Recreates containers if configuration changed

---

**Q19: How do containers communicate in our project?**

**A:**

**Frontend → Backend Communication:**

1. **Frontend code** makes request to `http://backend:8000/square`
2. **Docker DNS** (built into bridge network) resolves `backend` hostname
3. DNS returns **backend container's IP** (e.g., 172.18.0.2)
4. **Request sent** via internal Docker network
5. **Backend receives** request on port 8000
6. **Backend processes** and returns response
7. **Frontend receives** response and displays to user

**Why it works:**
- Both services on same network (myapp-network)
- Docker provides automatic DNS resolution
- Service names act as hostnames
- No need for container IPs (dynamic)

**External Access:**
- User browser → Frontend: `http://localhost:8501` (host:container port mapping)
- User → Backend API: `http://localhost:8000` (for direct API testing)

---

**Q20: Difference between virtualization and containerization?**

**A:**

| Aspect | Virtual Machines | Containers |
|--------|------------------|------------|
| **Isolation** | Full OS isolation | Process-level isolation |
| **Size** | Gigabytes (GBs) | Megabytes (MBs) |
| **Startup Time** | Minutes | Seconds |
| **Performance** | Slower (hypervisor overhead) | Near-native |
| **Resource Usage** | High (each VM has own OS) | Low (shares host OS kernel) |
| **Portability** | Less portable | Highly portable |
| **Use Case** | Strong isolation needed | Microservices, DevOps |

**When to use VMs:**
- Running different OS types
- Strong isolation/security requirements
- Legacy applications

**When to use Containers:**
- Microservices architecture
- CI/CD pipelines
- Fast scaling required
- Cloud-native applications

---

## 🔧 Troubleshooting

### Common Issues and Solutions

**Issue 1: Port Already in Use**
```
Error: Bind for 0.0.0.0:8000 failed: port is already allocated
```

**Solution:**
```bash
# Check what's using the port (Windows)
netstat -ano | findstr :8000

# Kill the process
taskkill /PID <process_id> /F

# Or change port in docker-compose.yaml
ports:
  - "8001:8000"  # Use different host port
```

---

**Issue 2: Cannot Connect to Backend from Frontend**
```
Error: Connection refused or Name not known
```

**Solution:**
- Verify both containers are on same network
- Check service name spelling (case-sensitive)
- Use service name, not localhost
- Check backend is running: `docker-compose ps`

```python
# Wrong
url = "http://localhost:8000/square"

# Correct
url = "http://backend:8000/square"
```

---

**Issue 3: Changes Not Reflecting**
```
Code changes don't appear in running container
```

**Solution:**
```bash
# Rebuild images
docker-compose up --build

# Or rebuild specific service
docker-compose build backend
docker-compose up -d backend
```

---

**Issue 4: Container Exits Immediately**
```
Container starts and immediately exits
```

**Solution:**
```bash
# Check logs for errors
docker-compose logs backend

# Common causes:
# - Syntax error in Python code
# - Missing dependencies
# - Wrong CMD in Dockerfile
# - Port already in use
```

---

**Issue 5: Permission Denied Errors**

**Solution:**
```dockerfile
# Add user in Dockerfile
RUN adduser -D myuser
USER myuser
```

---

**Issue 6: Large Image Sizes**

**Solution:**
```dockerfile
# Use slim or alpine base images
FROM python:3.10-slim  # Good
FROM python:3.10-alpine  # Better (smaller)

# Clean up in same layer
RUN pip install -r requirements.txt && \
    rm -rf /root/.cache/pip

# Use multi-stage builds
# Use .dockerignore file
```

---

**Issue 7: docker-compose command not found**

**Solution:**
```bash
# Try with hyphen
docker-compose --version

# Or newer syntax (Docker Compose V2)
docker compose --version
```

---

## 📚 Additional Resources

### Important Files in Our Project

**1. docker-compose.yaml** - Orchestrates all services
**2. backend/Dockerfile** - Backend container definition
**3. frontend/Dockerfile** - Frontend container definition
**4. backend/main.py** - FastAPI application
**5. frontend/app.py** - Streamlit application
**6. requirements.txt** - Python dependencies

### Docker Commands Cheat Sheet

```bash
# Images
docker images                 # List images
docker build -t name .        # Build image
docker rmi <image>           # Remove image
docker pull <image>          # Pull from registry
docker push <image>          # Push to registry

# Containers
docker ps                    # List running containers
docker ps -a                 # List all containers
docker run <image>           # Run container
docker stop <container>      # Stop container
docker start <container>     # Start container
docker restart <container>   # Restart container
docker rm <container>        # Remove container
docker exec -it <container> bash  # Enter container

# Logs & Debugging
docker logs <container>      # View logs
docker logs -f <container>   # Follow logs
docker inspect <container>   # Inspect container
docker stats                 # Resource usage

# Networks
docker network ls            # List networks
docker network create <name> # Create network
docker network inspect <name># Inspect network

# Volumes
docker volume ls             # List volumes
docker volume create <name>  # Create volume
docker volume inspect <name> # Inspect volume

# System
docker system df             # Disk usage
docker system prune          # Clean up
docker info                  # System information
```

### Docker Compose Cheat Sheet

```bash
docker-compose up            # Start all services
docker-compose up -d         # Start in background
docker-compose down          # Stop and remove
docker-compose ps            # List services
docker-compose logs          # View logs
docker-compose logs -f       # Follow logs
docker-compose build         # Build images
docker-compose restart       # Restart services
docker-compose stop          # Stop services
docker-compose start         # Start services
docker-compose exec <service> bash  # Enter service
docker-compose scale <service>=3    # Scale service
```

---

## 🎯 Key Takeaways

### What We Learned:

1. **Docker Basics**
   - Containers provide isolated, consistent environments
   - Images are blueprints, containers are running instances
   - Dockerfiles define how to build images

2. **Multi-Container Applications**
   - Docker Compose orchestrates multiple services
   - Services communicate via Docker networks
   - Service names act as DNS hostnames

3. **Microservices Architecture**
   - Separation of concerns (frontend/backend)
   - Independent scaling and deployment
   - Easier maintenance and updates

4. **Best Practices**
   - Layer caching optimization
   - Small base images
   - Security considerations
   - Documentation with EXPOSE and comments

5. **Debugging & Troubleshooting**
   - Reading logs effectively
   - Using docker exec for investigation
   - Network and connectivity troubleshooting

---

## 🚀 Next Steps

To extend this project, consider:

1. **Add Database Service**
   - PostgreSQL or MongoDB container
   - Persistent data with volumes

2. **Add Authentication**
   - JWT tokens
   - User management

3. **Add Load Balancer**
   - Nginx reverse proxy
   - Scale multiple backend instances

4. **CI/CD Pipeline**
   - GitHub Actions
   - Automated testing and deployment

5. **Production Deployment**
   - Environment variables for configuration
   - Health checks
   - Docker Swarm or Kubernetes orchestration

6. **Monitoring & Logging**
   - Prometheus and Grafana
   - ELK Stack (Elasticsearch, Logstash, Kibana)

---

## 📝 Summary

This project demonstrates a complete **microservices application** using:
- **FastAPI** (Backend API)
- **Streamlit** (Frontend UI)
- **Docker** (Containerization)
- **Docker Compose** (Orchestration)

**Key Achievements:**
✅ Created isolated, reproducible environments  
✅ Implemented inter-service communication  
✅ Understood Docker architecture and networking  
✅ Mastered Docker and Docker Compose commands  
✅ Applied container best practices  

This documentation serves as a complete reference for understanding Docker concepts and implementing containerized applications. Use it for revision, interviews, and building more complex systems.

---

**Project Repository Structure:**
```
Docker_/
├── README.md (this file)
└── my-app/
    ├── docker-compose.yaml
    ├── backend/ (FastAPI service)
    └── frontend/ (Streamlit service)
```

**Access Points:**
- Frontend UI: http://localhost:8501
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

---

*Last Updated: February 13, 2026*  
*Author: Your Name*  
*Purpose: Docker Learning & Interview Preparation*
