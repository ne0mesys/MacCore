#!/usr/bin/env python3 

import platform
import os
import time 
import sys
from generator import generate_random_mac
from validator import normalize_mac, check_mac, get_mac_type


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
{CYAN}    [1]{WHITE} Generate MAC
{CYAN}    [2]{WHITE} Select vendor
{CYAN}    [3]{WHITE} Validate MAC
{CYAN}    [4]{WHITE} List network interfaces
{CYAN}    [5]{WHITE} View current MAC

{RED}    [0]{WHITE} Exit
"""
    print(menu)


def generate_mac(): 
    clear_screen()
    print_banner()
    mac = generate_random_mac()

    print(f"""
{GREEN}  [*] MAC Address generated succesfully!{RESET}
{GREEN}  [*] {WHITE}Generated MAC: {YELLOW}{mac}{RESET}
{GREEN}  [*] {WHITE}Type: Locally administered unicast{RESET}

    {CYAN}[1] {WHITE} Return to Menu
    {CYAN}[2] {WHITE} Regenerate again
    {CYAN}[3] {WHITE} Use this MAC Address

    {RED}[0] {WHITE} Exit
      """)

    choice = input(f"\t{GREEN}>> {WHITE}").strip()

    if choice == "1": 
        exit 

    if choice == "2": 
        generate_mac()

    if choice == "3": 
        clear_screen()
        print_banner()
        print(f"\n{GREEN}[*]{RESET} Setting up the Mac Address...\n") 
        if os.geteuid() != 0: 
            print(f"{RED}[!] Error: user does not have root privileges!\n")
            return 1
        else:
            interface = input(f"{GREEN}[*]{RESET} Enter your interface: {GREEN}") 
            os.system(f"sudo macchanger -m {mac} {interface} >/dev/null")
            time.sleep(1)
            print(f"\n{GREEN}[*] New MAC Address established ({YELLOW}{mac}{RESET})")
            input(f"\n{YELLOW}Press Enter to return to Menu...{RESET}")
            

    if choice == "0": 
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


def start(): 

    enable_colors()
    
    while True:
        clear_screen()
        print_banner()
        print_menu()

        choice = input(f"\t{GREEN}>> {WHITE}").strip()

        if choice == "0":
            break

        if choice == "1": 
            if generate_mac() == 1:
                sys.exit(0)

        if choice == "3": 
            if validate_mac() == 1: 
                sys.exit(0)

        else: 
            pass
