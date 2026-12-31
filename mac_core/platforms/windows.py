#!/usr/bin/env python3

import re
import subprocess

def interface_exists(interface: str) -> bool: 

    result = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-Command",
                f"Get-NetAdapter -Name '{interface}' -ErrorAction SilentlyContinue"
            ],
            capture_output = True,
            text = True
            )

    return result.returncode == 0 and bool(result.stdout.strip())


def current_mac(interface: str) -> str:

    if not interface_exists(interface):
        raise ValueError(f"Interface '{interface}' not found ")

    result = subprocess.run(
        [
            "powershell",
            "-NoProfile",
            "-Command",
            f"(Get-NetAdapter -Name '{interface}').MacAddress"
        ],
        capture_output=True,
        text=True,
        check=True
    )

    mac = result.stdout.strip().replace("-", ":")

    if not re.fullmatch(r"[0-9A-Fa-f]{2}(?::[0-9A-Fa-f]{2}){5}", mac):
        raise ValueError("Could not retrieve MAC address")

    return mac.upper()


def list_interfaces() -> list:

    result = subprocess.run(
        [
            "powershell",
            "-NoProfile",
            "-Command",
            "Get-NetAdapter | Select-Object -ExpandProperty Name"
        ],
        capture_output=True,
        text=True,
        check=True
    )

    interfaces = [
        line.strip()
        for line in result.stdout.splitlines()
        if line.strip()
    ]

    return interfaces


