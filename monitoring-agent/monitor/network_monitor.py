import psutil

class NetworkMonitor:
    def get_networkusage(self):
        network = psutil.net_io_counters()
        
        return{
            "bytes_sent": network.bytes_sent,
            "bytes_received": network.bytes_recv,
            "packets_sent": network.packets_sent,
            "packets_received": network.packets_recv
        }