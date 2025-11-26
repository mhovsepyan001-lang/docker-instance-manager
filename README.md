# Docker Instance Manager

## 📌 Description
Docker Instance Manager is a simple CLI-based application that allows users to create, list, manage, and delete Linux Docker containers.  
The application uses the Docker SDK for Python and provides a clean interface for managing container instances from the command line.

This project fully satisfies the assignment requirements: container creation, resource limits, lifecycle management, and container listing.

---

## 🚀 Features

### ✔ 1. List Instances
Displays all existing containers with:
- Name  
- Status (running / stopped)  
- CPU usage  
- RAM usage  
- Allocated CPU  
- Allocated RAM  

### ✔ 2. Create Instance
Creates a new Linux Docker container using:
- **Name**
- **CPU limit (cores)**
- **RAM limit (MB)**

Uses the static `ubuntu:latest` image for all containers.

### ✔ 3. Start Instance
Starts an existing (stopped) container.

### ✔ 4. Stop Instance
Stops a running container.

### ✔ 5. Delete Instance
Deletes a container by name (`force=True`), even if it is running.

---

## 🏗 Technologies Used
- Python 3.12  
- Docker SDK for Python  
- Docker Engine  
- WSL2 (Ubuntu)  
- CLI Interface  

---

## 📁 Project Structure

```
Meri-Hovsepyan/
│── docker_manager/
│     ├── app.py              # CLI interface
│     ├── docker_logic.py     # Docker engine functions
│     ├── venv/               # Virtual environment (optional)
│     └── README.md
```

---

## ▶ How to Run the Project

### 1️⃣ Open WSL (Ubuntu)
Navigate to the project directory:

```bash
cd /mnt/c/Users/Meri/Desktop/Meri_Hovsepyan/docker_manager
```

### 2️⃣ Activate the virtual environment

If the venv already exists:
```bash
source venv/bin/activate
```

If not, create it first:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install dependencies

Install from requirements:

```bash
pip install docker psutil
```

### 4️⃣ Test Docker connection

```bash
docker ps
```

If you see a table (even empty), Docker is working.

### 5️⃣ Run the application

```bash
python app.py
```

---

## 🧪 Example CLI Output

```
==== Docker Instance Manager ====
1. List instances
2. Create instance
3. Start instance
4. Stop instance
5. Delete instance
0. Exit
Choose option:
```

---

## 📌 Conclusion
This project implements a fully functioning Docker instance manager with all required features:
- Container creation  
- Resource limitation (CPU, RAM)  
- Status control (start/stop)  
- Full deletion  
- Detailed listing  

The user interacts through a simple command-line interface.  
The project structure and functionality fully match the assignment requirements.

---

## 👩‍💻 Author
**Meri Hovsepyan**
