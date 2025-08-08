import psutil
import time

LOG_FILE = "network_connections.log"

def log_active_connections():
    with open(LOG_FILE, "a") as f:
        f.write(f"\n=== Snapshot at {time.strftime('%Y-%m-%d %H:%M:%S')} ===\n")
        connections = psutil.net_connections()
        for conn in connections:
            laddr = f"{conn.laddr.ip}:{conn.laddr.port}" if conn.laddr else ""
            raddr = f"{conn.raddr.ip}:{conn.raddr.port}" if conn.raddr else ""
            status = conn.status
            pid = conn.pid
            f.write(f"PID: {pid} | Local: {laddr} | Remote: {raddr} | Status: {status}\n")

if __name__ == "__main__":
    print(f"Logging active connections to {LOG_FILE} every 5 seconds...")
    try:
        while True:
            log_active_connections()
            time.sleep(5)
    except KeyboardInterrupt:
        print("\nStopped by user.")
