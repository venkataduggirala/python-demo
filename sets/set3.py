import set2
import sys
server_name = sys.argv[1]
status = set2.get_server_config(server_name)
print(f"{server_name} status: {status}")