#!/usr/bin/env python3

import subprocess
import re


def set_mac(interface: str, mac: str) -> bool: 
    if not interface_exists(interface): 
        raise ValueError(f"Interface: '{interface}' not found")

    subprocess.run(
        ["ip", "link", "set", "dev", interface, "down"],
        capture_output = True
    )

    result = subprocess.run(
        ["ip", "link", "set", "dev", interface, "address", mac],
        capture_output = True
    )

    subprocess.run(
        ["ip", "link", "set", "dev", interface, "up"],
        capture_output = True,
        text = True
    )

    if result.returncode != 0: 
        raise RuntimeError(result.stderr.strip() or "Failed to set the MAC")

    return True

def interface_exists(interface: str) -> bool: 
    result = subprocess.run(
            ["ip", "link", "show", "dev", interface],
            capture_output = True,
            text = True
            )
    return result.returncode == 0

def current_mac(interface: str): 
    
    if not interface_exists(interface): 
        raise ValueError(f"Interface '{interface}' not found") 

    result = subprocess.run(
            ["ip", "-o", "link", "show", "dev", interface],
            capture_output = True,
            text = True,
            check = True
    )
    match = re.search(r"\blink/ether\s+([0-9a-fA-F:]{17})", result.stdout)

    if not match: 
        raise ValueError("Could not retrieve MAC Address\n")

    return match.group(1).upper()


def list_interfaces():
    
    result = subprocess.run(
            ["ip", "-o", "link", "show"], 
            capture_output = True,
            text = True,
            check = True
    )

    interfaces = []

    for line in result.stdout.splitlines(): 
        match = re.match(r"\d+:\s+([^:@]+)", line) 

        if match: 
            interfaces.append(match.group(1))

    return interfaces


