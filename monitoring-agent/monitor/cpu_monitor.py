import psutil

class CPUMonitor:
    def get_cpu_usage(self):
        return {
            "usage":psutil.cpu_percent(interval=1)
            #monitor cpu value after 1 second
        }
        
        