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

def set_mac(interface: str, mac: str) -> bool: 

    if not interface_exists(interface): 
        raise ValueError(f"Interface '{interface}' not found")

    # We clean up the mac 
    clean_mac = mac.replace(":", "-").upper()

    if not re.fullmatch(r"[0-9A-F]{2}(?:-[0-9A-F]{2}){5}", clean_mac):
        raise ValueError(f"Invalid MAC address format: {mac}")

    result = subprocess.run(
        [
            "powershell",
            "-NoProfile", 
            "-Command", 
            f"Set-NetAdapter -Name '{interface}' -MacAddress '{clean_mac}' -Confirm:$false"
        ],
        capture_output = True,
        text = True
    )

    if result.returncode != 0: 
        error = result.stderr.strip() or result.stdout.strip() or "Unknown error"

        if (
            "not supported" in error.lower()
            or "no se admite" in error.lower()
            or "not implemented" in error.lower()
            or "networkaddress" in error.lower()
        ):
            raise RuntimeError(
                f"Adapter '{interface}' does not support MAC change. "
                f"Check Device Manager > {interface} > Advanced > Network Address."
            )

        if (
            "access is denied" in error.lower()
            or "access denied" in error.lower()
            or "denegado" in error.lower()
            or "privilege" in error.lower()
        ):
            raise RuntimeError(
                f"Access denied. Run the program as Administrator."
            )

        raise RuntimeError(error)

    return True
