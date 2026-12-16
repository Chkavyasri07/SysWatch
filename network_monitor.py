import psutil
import socket
import time


def check_connection():
    try:
        with socket.create_connection(
            ("1.1.1.1", 443), timeout=2
        ):
            return "Connected"

    except OSError:
        return "Unavailable"


def get_ip_address():
    try:
        return socket.gethostbyname(socket.gethostname())

    except OSError:
        return "Unavailable"


def get_network_speed():
    before = psutil.net_io_counters()

    start_time = time.monotonic()
    time.sleep(1)

    after = psutil.net_io_counters()
    elapsed = time.monotonic() - start_time

    download = after.bytes_recv - before.bytes_recv
    upload = after.bytes_sent - before.bytes_sent

    return {
        "download": round(download * 8 / (elapsed * 1000000), 2),
        "upload": round(upload * 8 / (elapsed * 1000000), 2)
    }


if __name__ == "__main__":
    print("Connection:", check_connection())
    print("IP Address:", get_ip_address())
    print(get_network_speed())