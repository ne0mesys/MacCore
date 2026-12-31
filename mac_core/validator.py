
#!/usr/bin/env python3

import re

MAC_PATTERN = re.compile(
    r"^(?:[0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2}$"
)


def normalize_mac(mac: str) -> str:

    mac = mac.strip().replace("-", ":")

    if not MAC_PATTERN.fullmatch(mac):
        raise ValueError("Invalid MAC Address format")

    return mac.upper()


def check_mac(mac: str) -> bool:

    try: 
        normalize_mac(mac)
        return True
    except (ValueError, AttributeError): 
        return False 


def get_mac_type(mac: str) -> str:

    if not check_mac(mac): 
        raise ValueError("Invalid MAC Address")

    normalized = normalize_mac(mac)
    first_octet = int(normalized.split(":")[0], 16)

    return {
        "format": "48-bit",
        "administration": (
            "Locally administered"
            if first_octet & 0x02
            else "Universally administered"
        ),
        "transmission": (
            "Multicast"
            if first_octet & 0x01
            else "Unicast"
        ),
    }
