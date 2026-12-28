def main():
 import os,json
 print(json.dumps(dict(tool='MultiOS_Boot_Latency_Profiler',load=os.getloadavg())))
if __name__=="__main__": main()
