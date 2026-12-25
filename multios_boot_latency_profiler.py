import os,json
print(json.dumps(dict(tool='MultiOS_Boot_Latency_Profiler',load=os.getloadavg())))
