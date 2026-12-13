def update_server_config(file_path,key,value):
    #Read existing configuration file
    with open(file_path,'r') as file:
        lines = file.readlines()

    #Update the  existing configuration file
    with open(file_path,'w') as file:
          for line in lines:
            if key in line:
               print(f"key is",key)
               print(f"value is",value)
               file.write(key + "=" + value + "\n")
            else:
               print(f"key is",key)
               file.write(line)


server_file_path = 'server.conf'    
key_to_update = 'MAX_CONNECTIONS'
new_value = '100'

update_server_config(server_file_path, key_to_update, new_value)