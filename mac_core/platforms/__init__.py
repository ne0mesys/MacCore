
import platform

SYSTEM = platform.system()

if SYSTEM == "Linux":
    from .linux import (
        list_interfaces,
        current_mac,
        interface_exists,
        set_mac
    )

elif SYSTEM == "Windows":
    from .windows import (
        list_interfaces,
        current_mac,
        interface_exists,
        set_mac
    )

else:
    raise OSError(f"Unsupported operating system: {SYSTEM}")

