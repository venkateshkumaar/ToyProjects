import asyncio
import platform

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Add device metadata (name + icon)
DEVICES = [
    {"ip": "8.8.8.8", "name": "Google DNS", "icon": "fas fa-globe"},
    {"ip": "1.1.1.1", "name": "Cloudflare DNS", "icon": "fas fa-cloud"},
    {"ip": "192.168.1.1", "name": "Router", "icon": "fas fa-network-wired"},
    {"ip": "10.0.0.99", "name": "Test Device", "icon": "fas fa-server"},
    {"ip": "10.0.140.1", "name": "Office Gateway", "icon": "fas fa-building"},
    {"ip": "10.0.140.2", "name": "Cre-Switch", "icon": "fas fa-server"},
]

# Allow Flask (port 5000) to call FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


async def ping_device(device):
    ip = device["ip"]
    param = "-n" if platform.system().lower() == "windows" else "-c"

    process = await asyncio.create_subprocess_exec(
        "ping",
        param,
        "1",
        ip,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )

    await process.communicate()

    status = "online" if process.returncode == 0 else "offline"

    return {"ip": ip, "name": device["name"], "icon": device["icon"], "status": status}


@app.get("/api/status")
async def get_status():
    results = await asyncio.gather(*(ping_device(d) for d in DEVICES))
    results.sort(key=lambda x: x["status"] == "online")
    return results
