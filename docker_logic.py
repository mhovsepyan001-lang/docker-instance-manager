import docker
import psutil
client = docker.from_env()
IMAGE = "ubuntu:latest"
def list_instances():
    containers = client.containers.list(all = True)
    result = []
    for c in containers:
        stats = c.stats(stream=False)
        cpu = stats["cpu_stats"]["cpu_usage"]["total_usage"]
        mem = stats["memory_stats"]["usage"]
        result.append({
            "name": c.name,
            "status": c.status,
            "cpu_usage": cpu,
            "ram_usage": mem,
        })
        return result
def create_instance(name, cpu_limit, ram_limit):
    container = client.containers.run(
        IMAGE,
        name=name,
        detach=True,
        tty=True,
        cpu_quota=int(cpu_limit) * 100000,
        mem_limit=f"{ram_limit}m"
    )
    return container

def start_instance(name):
    container = client.containers.get(name)
    container.start()
def stop_instance(name):
    container = client.containers.get(name)
    container.stop()
def delete_instance(name):
    container = client.containers.get(name)
    container.remove(force=True)
