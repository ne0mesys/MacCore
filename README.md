# 🛰️ MacCore

## Welcome

This software serves as a cybersecurity tool for anonymizing. It helps the user to 
customize the **MAC Address** of the device, avoiding to get identified within 
any network. 

The **MAC Address** is a 48-bit unique identifier assigned to every network interface. This means
that by changing it (MAC Spoofing) lets your device present itself to network under a 
different identity than the factory one, without modifying the hardware. This prevents any tracking on a Wi-Fi network.

This tool generates MAC addresses randomly, however, a large list of vendor is provided, in order for the user to select the desired vendor prefix. 

In order to execute this software **you will need administrator privileges!**.

This tool is developed strictly for educational and ethical purposes. I DO NOT take any responsibility for the misuse of this tool. 

By ne0mesys

## How vendor spoofing works

```
Before:  [Computer]  MAC 00:1A:2B:XX:XX:XX  ──▶  identified as Dell
                              │
                              │  change MAC address
                              ▼
After:   [Computer]  MAC 3C:5A:B4:XX:XX:XX  ──▶  identified as Apple
```

> **Note:** This only affects how the address is identified by OUI lookup tools. It does not change the actual hardware or fully impersonate the vendor on networks that perform deeper fingerprinting. 

## Requirements 

### For Linux

`iproute2` (the `ip` command) is required to list interfaces and read/change MAC addresses. It is usually pre-installed on modern distributions. If not, you can install it with:

```
sudo apt update 
sudo apt install iproute2
```

You will also need **macchanger** to restore the permanent MAC address (option `[6] Reset to Default`): 

```
sudo apt install macchanger 
```

Without these tools the software won't work properly.

### For Arch Linux

`iproute2` (the `ip` command) is required to list interfaces and read/change MAC addresses. It is usually pre-installed on modern distributions. If not, you can install it with:

```
sudo pacman -S iproute2
```

You will also need **macchanger** to restore the permanent MAC address:

```
sudo pacman -S macchanger
```

Without these tools the software won't work properly. 

### For Windows 

PowerShell (with the built-in `NetAdapater` module) is required to list interfaces and read/change MAC addresses. It comes pre-installed on Windows 10/11.

**Administrator privileges are required** to change MAC addresses. Open PowerShell as Administrator.

> **Note:** Changing the MAC address on Windows depends on the network card driver. Some adapters (for example, Intel Wi-Fi 6E AX211) do not support MAC spoofing at the driver level, and the change will fail with `Adapter does not support MAC change`. Ethernet adapters and external USB adapters generally have better compatibility.

## Installation 

### For Linux

Here's a short documentation about how to install the software for Linux users:
```
sudo apt install git
sudo git clone https://github.com/ne0mesys/MacCore.git
cd MacCore
sudo pip install -e .
```

### For Arch Linux

Here's a short documentation about how to install the software for Arch Linux users:
```
sudo pacman -S git
sudo git clone https://github.com/ne0mesys/MacCore.git
cd MacCore
sudo pip install -e .
```

### For Windows
```
powershell 
git clone https://github.com/ne0mesys/MacCore.git
cd MacCore
pip install -e .
```

> **Note:** If `git` is not installed, you can download it with `winget install Git.git`
> **Note:** If `pip` is not recognized, use: `python -m pip install -e .` 

## Execution 

Once installed, run MacCore with root privileges: 

```bash 
sudo maccore 
``` 

> **Note:** if the `maccore` command is nout found, use: `sudo python3 -m mac_core.main`

Alternatively, if we are in the same folder of the software, we can proceed to enable its execution. We can do this with the following command: 
```
cd mac_core
chmod +x *
```

The software includes the Shebang line ```#!/usr/bin/env python3``` which allows the user to execute it directly. We can do this using the command ```./main.py```. 

However, it would be necessary to have the script **always** in the same directory we are in. Therefore, I highly suggest to move a copy with execution permits to the **$PATH** so we use it as a command: ```maccore```

In order to do this perform the next commands in the terminal: 
```
sudo cp main.py /usr/local/bin/maccore
sudo chmod +x /usr/local/bin/maccore
```

**Now you are able to use the software as a command in the terminal!**

**Try it with the command** ```maccore```

## About

This tool has been created in order to avoid getting identified whenever we are connected to a Wi-Fi network, hence, helping the anonymity and feel safer whenever we are online. I have decided to use the software **macchanger**, due to the amount of options that brings this tool with and therefore, speeding up the whole process. 

This software rather than just allowing to change a device's MAC Address, allows to perform actions connected to a Wi-Fi network anonymously. In order to accomplish this, I have decided to implement a large list of vendors that the user can select in order to set the MAC address with a specific vendor preffix, therefore, once it is detected, it will be detected as the device associated with that vendor prefix. 

There are no use of parameters at the time to execute this software. It is well-design with a terminal-based interface (TUI), in order to speed up the whole command-typing process. Last but not least, it is important to mention that this software may or may not work depending on the type of hardware your device has - some of the network interfaces allow the MAC address to be changed, while other do not. 

## Author: 

* Ne0mesys

Feel free to open an Issue...
```
E-Mail at: ne0mesys.acc@gmail.com
```
