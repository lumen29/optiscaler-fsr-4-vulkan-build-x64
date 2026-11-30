# OptiScaler FSR 4 (v3.8.4) — Portable Workspace Helper (build 849f7165)
import json
import os
import platform

APP_METADATA = {
    "name": "OptiScaler FSR 4",
    "version": "v3.8.4",
    "build_id": "849f7165",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
