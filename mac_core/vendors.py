#!/usr/bin/env python3

import os
import json 
import secrets


_VENDORS_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "data", 
    "vendors.json"
)

_cache = None


def _load(): 
    global _cache 
    if _cache is not None: 
        return _cache 

    if not os.path.exists(_VENDORS_PATH): 
        raise FileNotFoundError(f"vendors.json not found at {_VENDORS_PATH}")

    with open (_VENDORS_PATH, "r", encoding="utf-8") as f: 
        raw = json.load(f)

    vendors = {}
    for oui, name in raw.items(): 
        key = oui.replace(":", "").replace("-", "").upper()
        if len(key) != 6:
            raise ValueError(f"Invalid OUI '{oui}' in vendors.json") 
        vendors[key] = name.strip()


    _cache = vendors 
    return _cache


def list_vendors(): 

    return _load() 


def vendor_names(): 
    return sorted(set(_load().values()))


def ouis_for_vendor(name: str): 
    name_lower = name.lower()
    return [
        f"{oui[0:2]}:{oui[2:4]}:{oui[4:6]}"
        for oui, vendor in _load().items()
        if vendor.lower() == name_lower
    ]


def generate_vendor_mac(vendor: str) -> str:
    ouis = ouis_for_vendor(vendor)

    if not ouis: 
        raise ValueError(f"Vendor '{vendor}' not found in vendors.json")

    oui = secrets.choice(ouis).replace(":", "")
    tail = secrets.token_bytes(3)

    mac_bytes = bytearray(bytes.fromhex(oui) + tail) 
    mac_bytes[0] = mac_bytes[0] & 0xFC

    return ":".join(f"{b:02X}" for b in mac_bytes)




