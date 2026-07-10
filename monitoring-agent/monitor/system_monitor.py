from monitor.cpu_monitor import CPUMonitor
from monitor.disk_monitor import DiskMonitor
from monitor.network_monitor import NetworkMonitor
from monitor.ram_monitor import RAMMonitor

from datetime import datetime

class SystemMonitor:
    def __init__(self):
        self.cpu = CPUMonitor()
        self.ram = RAMMonitor()
        self.disk= DiskMonitor()
        self.network = NetworkMonitor()
    
    def collect_matrics(self):
        return {
            "cpu":self.cpu.get_cpu_usage(),
            "ram":self.ram.get_ramusage(),
            "disk":self.disk.get_diskusage(),
            "network":self.network.get_networkusage(),
            "timestamp":datetime.utcnow().isoformat()            
        }
            