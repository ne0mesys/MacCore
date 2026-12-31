#!/usr/bin/env python3

import secrets

def generate_random_mac(): 

    mac_bytes = bytearray(secrets.token_bytes(6))

    # Set locally administered bit and clear mutlicat bit
    mac_bytes[0] = (mac_bytes[0] & 0xFC) | 0x02

    return ":".join(f"{byte:02X}" for byte in mac_bytes)
