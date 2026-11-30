#scanning logic
from concurrent.futures import ThreadPoolExecutor
import socket


def scan_port(host: str, port: int, timeout: float = 1.0) -> tuple[int, bool]:
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return port, True
    except OSError:
        return port, False


def scan_ports(
    host: str,
    ports: range | list[int],
    timeout: float = 1.0,
    workers: int = 100,
) -> list[int]:
    open_ports: list[int] = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {
            executor.submit(scan_port, host, port, timeout): port
            for port in ports
        }
        for future in futures:
            port, is_open = future.result()
            if is_open:
                open_ports.append(port)
    return sorted(open_ports)


if __name__ == "__main__":
    target = "127.0.0.1"
    print(f"Scanning {target} (ports 1-1024)...")
    found = scan_ports(target, range(1, 1025))
    print("Open ports:", found)