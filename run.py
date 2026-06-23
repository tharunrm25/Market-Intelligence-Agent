import os
import sys
import json
import time
import threading
import subprocess
from scheduler.local_scheduler import start_scheduler, stop_scheduler

def load_monitor_symbols():
    try:
        with open("scheduler/alert_rules.json", "r") as f:
            data = json.load(f)
            return data.get("symbols", [])
    except Exception:
        return []

def main():
    os.makedirs("outputs", exist_ok=True)
    symbols = load_monitor_symbols()
    
    print("=========================================")
    print("Starting Market Intelligence Agent...")
    print(f"Monitored Symbols: {symbols}")
    print("Streamlit UI running on: http://localhost:8501")
    print("=========================================")

    scheduler_thread = threading.Thread(target=start_scheduler, args=(symbols,), daemon=True)
    scheduler_thread.start()

    try:
        subprocess.run(["streamlit", "run", "ui/app.py", "--server.port", "8501"])
    except KeyboardInterrupt:
        print("\nShutting down gracefully...")
        stop_scheduler()
        sys.exit(0)

if __name__ == "__main__":
    main()