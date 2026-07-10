from monitor.system_monitor import SystemMonitor
import json
import time
import requests
import socket


API_URL = "http://localhost:5000/api/metrics"

def start_monitoring():

    system_monitor = SystemMonitor()
    machine_id = socket.gethostname() 
    
    print(f"[{machine_id}] Monitoring is start now")
    print(f"URL: {API_URL}\n")    
    while True:
        try:
           
            metrics = system_monitor.collect_matrics()
            metrics["machine_id"] = machine_id
            
            response = requests.post(API_URL, json=metrics)
            

            if response.status_code == 200:
                print(f"[{time.strftime('%H:%M:%S')}] send success")
            else:
                print(f"[{time.strftime('%H:%M:%S')}] error {response.status_code}")

        except requests.exceptions.RequestException:
            print(f"[{time.strftime('%H:%M:%S')}] Backend server is doesn't on")

        time.sleep(5)


if __name__ == "__main__":
    start_monitoring()




