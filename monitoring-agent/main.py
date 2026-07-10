from monitor.system_monitor import SystemMonitor
import json
system_monitor = SystemMonitor()

materics = system_monitor.collect_matrics()

print(json.dumps(materics,indent=4))




