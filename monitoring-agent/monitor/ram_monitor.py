import psutil

class RAMMonitor:
    def get_ramusage(self):
        memory = psutil.virtual_memory()
        return {
            "total":memory.total,
            "used":memory.used,
            "available":memory.available,
            "usage":memory.percent
        }
        