import psutil

class DiskMonitor:
    def get_diskusage(self):
        
        disk = psutil.disk_usage("/")
        
        return {
            "total":disk.total,
            "used":disk.used,
            "free":disk.free,
            "usage":disk.percent
        }
        