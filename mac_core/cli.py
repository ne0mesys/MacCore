#!/usr/bin/env python3

import os
import sys
import time
import platform
import subprocess

# cli.py
from .generator import generate_random_mac
from .validator import normalize_mac, check_mac, get_mac_type
from .vendors import vendor_names, generate_vendor_mac
from .platforms import list_interfaces, current_mac, interface_exists, set_mac

# ANSI COLORS
GREEN = "\033[92m"
CYAN = "\033[96m"
WHITE = "\033[97m"
RED = "\033[91m"
RESET = "\033[0m"
DIM = "\033[2m"
YELLOW = "\033[0;33m"


def enable_colors(): 
    if platform.system() == "Windows":
        os.system("")


def clear_screen(): 
    os.system("cls" if platform.system() == "Windows" else "clear")


def typing(text, delay=0.002):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)

        
def is_admin():
    if platform.system() == "Windows": 
        import ctypes 
        return ctypes.windll.shell32.IsUserAdmin() != 0

    return os.geteuid() == 0


def print_banner():
    banner = r"""
 __  __             _____
|  \/  |           / ____|
| \  / | __ _  ___| |     ___  _ __ ___
| |\/| |/ _` |/ __| |    / _ \| '__/ _ \
| |  | | (_| | (__| |___| (_) | | |  __/
|_|  |_|\__,_|\___|\_____\___/|_|  \___|

        MacCore v1.0 by ne0mesys
"""
    typing(GREEN + banner + RESET, 0.001)


def print_menu():
    menu = f"""
{CYAN}    [1]{WHITE} Randomize MAC
{CYAN}    [2]{WHITE} Select vendor
{CYAN}    [3]{WHITE} Validate MAC
{CYAN}    [4]{WHITE} List network interfaces
{CYAN}    [5]{WHITE} View current MAC
{CYAN}    [6]{WHITE} Reset to Default 

{RED}    [0]{WHITE} Exit
"""
    print(menu)


def select_interface():

    try:
        interfaces = list_interfaces()

    except (OSError, RuntimeError) as error:
        print(f"{RED}[!] Could not retrieve interfaces: {error}{RESET}")
        input("\n        Press Enter to continue...")
        return None

    if not interfaces:
        print(f"{RED}[!] No network interfaces found.{RESET}")
        input("\n        Press Enter to continue...")
        return None

    print(f"""

{YELLOW}  [*]{WHITE} Available interfaces:{RESET}
""")

    for index, interface in enumerate(interfaces, start=1):
        print(f"""    {CYAN}[{index}]{RESET} {YELLOW}{interface}{RESET}""")

    print(f"""        
    {RED}[0]{RESET} Cancel
""")

    choice = input(f"        {GREEN}>> {WHITE}").strip()

    if choice == "0":
        return None

    if not choice.isdigit():
        print(f"\n{RED}    [!] Invalid selection.{RESET}")
        time.sleep(1)
        return None

    index = int(choice) - 1

    if index < 0 or index >= len(interfaces):
        print(f"\n{RED}    [!] Invalid selection.{RESET}")
        time.sleep(1)
        return None

    return interfaces[index]


def choose_interface(mac):

    while True:
        clear_screen()
        print_banner()

        interface = select_interface()

        if interface is None:
            return 0

        try:
            old_mac = current_mac(interface)

            print(f"""
{YELLOW}  [*] {WHITE}Interface selected: {YELLOW}{interface}{RESET}
{GREEN}  [*] {WHITE}Old MAC:   {GREEN}{old_mac}{RESET}
{YELLOW}  [*] {WHITE}New MAC:   {YELLOW}{mac}{RESET}
""")

        except (ValueError, OSError, RuntimeError) as error:
            print(f"\n{RED}[!] {error}{RESET}")
            input("\n        Press Enter to continue...")
            continue

        try:
            set_mac(interface, mac)
            applied = current_mac(interface)

            if applied.upper() == mac.upper():
                print(f"""
{GREEN}  [*] {WHITE}MAC applied successfully!
{GREEN}  [*] {WHITE}Current MAC: {GREEN}{applied}{RESET}
""")
            else:
                print(f"""
{YELLOW}  [!] {WHITE}MAC applied but current MAC differs:
{YELLOW}  [*] {WHITE}Expected: {YELLOW}{mac}{RESET}
{YELLOW}  [*] {WHITE}Current:  {YELLOW}{applied}{RESET}
""")

        except (ValueError, OSError, RuntimeError) as error:
            print(f"""
{RED}  [!] Could not apply MAC: {error}{RESET}
""")

        print(f"""    {CYAN}[1] {WHITE}Return to Menu
    {CYAN}[2] {WHITE}Select another interface
    {CYAN}[3] {WHITE}Generate another MAC 

    {RED}[0] {WHITE}Exit
""")

        choice = input(f"        {GREEN}>> {RESET}").strip()

        if choice == "1":
            return 2

        elif choice == "2":
            continue

        elif choice == "3": 
            return 0

        elif choice == "0":
            return 1


def generate_mac():

    while True:
        clear_screen()
        print_banner()

        mac = generate_random_mac()

        while True:

            print(f"""

{GREEN}  [*] MAC Address generated successfully!{RESET}

{YELLOW}  [*] {WHITE}Generated MAC: {YELLOW}{mac}{RESET}
{YELLOW}  [*] {WHITE}Type: Locally administered unicast{RESET}

    {GREEN}[1] {WHITE}Select network interface
    {CYAN}[2] {WHITE}Randomize another MAC
    {CYAN}[3] {WHITE}Return to Menu

    {RED}[0] {WHITE}Exit
""")

            choice = input(f"\t{GREEN}>> {WHITE}").strip()

            if choice == "3":
                return 0

            elif choice == "2":
                break

            elif choice == "1":

                result = choose_interface(mac)

                if result == 1:
                    return 1

                elif result == 2: 
                    return 2

                clear_screen()
                print_banner()

            elif choice == "0":
                return 1

            else:
                print(f"{RED}[!] Invalid option.{RESET}")
                time.sleep(1)


def view_current_mac():

    while True:

        clear_screen()
        print_banner()

        interfaces = list_interfaces()

        print(f"\n{GREEN}[*]{WHITE} Available interfaces:{RESET}\n")

        for interface in interfaces:
            print(f"    {GREEN}[*] {interface}{RESET}")

        interface = input(
        f"\n{GREEN}[*]{WHITE} Enter interface name: {GREEN}"
        ).strip()

        try:
            mac = current_mac(interface)

            print(f"\n{GREEN}[*]{WHITE} Current MAC: {YELLOW}{mac}{RESET}")

        except (ValueError, OSError, RuntimeError) as error:
            print(f"\n{RED}[!] {error}{RESET}")

        print(f"""
        {CYAN}[1] {WHITE}Return to Menu
        {CYAN}[2] {WHITE}Refresh interfaces

        {RED}[0] {WHITE}Exit
        """)

        choice = input(f"\t{GREEN}>> {RESET}").strip()

        if choice == "1":
            return

        elif choice == "2":
            continue

        elif choice == "0":
            return 1

def select_vendor():

    if not is_admin(): 
        print(f"""
{RED}  [!] User must have root privileges!\n""")
        sys.exit(1)

    clear_screen()
    print_banner()

    try: 
        names = vendor_names()
    except (FileNotFoundError, ValueError) as error: 
        print(f"""
{RED}  [!] {error}{RESET}
              """)

        input(f"{YELLOW}\n\tPress Enter to continue{RESET}")
        return None

    if not names: 
        print(f"""
{RED}  [!] No vendors found in vendors.json{RESET}
              """)
        input(f"{YELLOW}\n\tPress Enter to continue{RESET}")
        return None

    print(f"""
{GREEN}  [*]{WHITE} Available Vendors:     
    """)

    for index, name in enumerate(names, start=1):
        print(f"""  {CYAN}  [{index:>2}]{RESET} {YELLOW}{name}{RESET}""")

    print(f"""
{RED}  [0]{RESET} Cancel
          """)

    choice = input(f"\t{GREEN}>> {RESET}").strip()

    if choice == "0": 
        return None

    if not choice.isdigit():
        print(f"""
{RED}  [!] Invalid Section {RESET}""")
        time.sleep(1)
        return None

    index = int(choice) - 1
    if index < 0 or index >= len(names): 
        print(f"\n{RED}    [!] Invalid selection.{RESET}")
        time.sleep(1)
        return None

    return names[index]


def generate_vendor_mac_menu():
    while True:
        vendor = select_vendor()
        if vendor is None:
            return 0

        try:
            mac = generate_vendor_mac(vendor)
        except (ValueError, FileNotFoundError) as error:
            print(f"\n{RED}[!] {error}{RESET}")
            input("\n        Press Enter to continue...")
            continue

        clear_screen()
        print_banner()
        print(f"""

{GREEN}  [*] Vendor selected successfully!{RESET}

{YELLOW}  [*] {WHITE}Vendor: {YELLOW}{vendor}{RESET}
{YELLOW}  [*] {WHITE}MAC:    {YELLOW}{mac}{RESET}
{YELLOW}  [*] {WHITE}Type:   Universal unicast (vendor OUI){RESET}

    {GREEN}[1] {WHITE}Select network interface
    {CYAN}[2] {WHITE}Generate another MAC (same vendor)
    {CYAN}[3] {WHITE}Choose another vendor
    {CYAN}[4] {WHITE}Return to Menu

    {RED}[0] {WHITE}Exit
""")

        choice = input(f"\t{GREEN}>> {WHITE}").strip()

        if choice == "1":
            result = choose_interface(mac)
            if result == 1:
                return 1
            elif result == 2:
                return 2

        elif choice == "2":
            continue

        elif choice == "3":
            continue

        elif choice == "4":
            return 0

        elif choice == "0":
            return 1

        else:
            print(f"{RED}[!] Invalid option.{RESET}")
            time.sleep(1)


def list_interface():

    while True:
        clear_screen()
        print_banner()

        print(f"""
{YELLOW}  [*] {WHITE}Available interfaces:{RESET}
        """)

        try:
            interfaces = list_interfaces()

            for interface in interfaces:
                print(f"    {CYAN}[*]{YELLOW} {interface}{RESET}")

        except (OSError, RuntimeError) as error:
            print(f"{RED}[!] Error: {error}{RESET}")

        print(f"""
    {CYAN}[1] {WHITE}Return to Menu
    {CYAN}[2] {WHITE}Refresh interfaces

    {RED}[0] {WHITE}Exit
""")

        choice = input(f"\t{GREEN}>> {RESET}").strip()

        if choice == "1":
            return

        elif choice == "2":
            continue

        elif choice == "0":
            return 1


def validate_mac():
    while True:
        clear_screen()
        print_banner()
        print()

        mac = input(
            f"{GREEN}[*]{WHITE} Enter MAC Address: {GREEN}"
        ).strip()

        if not check_mac(mac):
            print(f"""
{RED}[!] Invalid MAC Address [!]{RESET}

    {CYAN}[1] {WHITE}Return to Menu
    {CYAN}[2] {WHITE}Revalidate again

    {RED}[0] {WHITE}Exit
""")

            choice = input(f"\t{GREEN}>> {WHITE}").strip()

            if choice == "1":
                return

            elif choice == "2":
                continue

            elif choice == "0":
                return 1

            else:
                continue

        normalized = normalize_mac(mac)
        info = get_mac_type(normalized)

        print(f"""
    {GREEN}[!] Valid MAC Address [!]{RESET}
    {GREEN}Address: {WHITE}{normalized}{RESET}
    {GREEN}Format: {WHITE}{info['format']}{RESET}
    {GREEN}Administration: {WHITE}{info['administration']}{RESET}
    {GREEN}Transmission: {WHITE}{info['transmission']}{RESET}
""")

        input(
            f"{YELLOW}Press Enter to return to menu...{RESET}"
        )
        return

def reset(): 

    clear_screen()
    print_banner()

    print(f"""
{GREEN}  [*] RESET TO DEFAULT [*] """)

    if not is_admin(): 
        print(f"""
{RED}  [!] User must have root privileges!\n""")

        input(f"{YELLOW}\tPress Enter to return to Menu...{RESET}")
        return 

    try: 
        interfaces = list_interfaces()
    
    except (OSError, RuntimeError) as error:
        print(f"""
{RED}  [!] Could not retrieve interfaces: {error}{RESET}
""")
        input(f"{YELLOW}Press Enter to return to Menu...{RESET}")
        return 

    if not interfaces:
        print(f"""
{RED}  [!] No interfaces found.{RESET}""")
        input(f"{YELLOW}Press Enter to return to Menu...{RESET}")
        return

    for interface in interfaces: 
        if interface == "lo": 
            continue 

        try: 
            old_mac = current_mac(interface) 

            result = subprocess.run(
                ["sudo", "macchanger", "-p", interface],
                capture_output = True,
                text = True 
            )

            if result.returncode != 0: 
                print(f"""
{RED}  [!]{WHITE} Interface: {CYAN}{interface}{RESET}
{RED}  [!] Failed to restore {result.stderr.strip()}{RESET}
                      """)
                continue 

            new_mac = current_mac(interface)

            print(f"""
{CYAN}  [*]{WHITE} Interface: {CYAN}{interface}{RESET}
{YELLOW}  [*]{WHITE} Previous Mac: {YELLOW}{old_mac}{RESET}
{CYAN}  [*]{WHITE} Permanent/Current Mac: {CYAN}{new_mac}{RESET} 
                       """)

        except (ValueError, OSError, RuntimeError) as error: 
            print(f"""
{CYAN}  [*]{WHITE} Interface: {CYAN}{interface}{RESET}
{RED}  [!] Could not reset: {error}{RESET}
                  """)

    input(f"{YELLOW}\tPress Enter to return to Menu")


def start(): 

    enable_colors()
    
    while True:
        clear_screen()
        print_banner()
        print_menu()

        choice = input(f"\t{GREEN}>> {WHITE}").strip()

        if choice == "0":
            break

        elif choice == "1": 
            result = generate_mac()

            if result == 1: 
                sys.exit(0)

        elif choice == "2": 
            result = generate_vendor_mac_menu()
            if result == 1:
                sys.exit(0)

        elif choice == "3": 
            if validate_mac() == 1: 
                sys.exit(0)

        elif choice == "4": 
            if list_interface() == 1:
                sys.exit(0)

        elif choice == "5":
            if view_current_mac() == 1:
                sys.exit(0)

        elif choice == "6": 
           reset()
                
        else: 
            pass
