servers = ["Ubuntu", "Windows", "Mac", "jellyfin", "ZeusFlix"]
for  server in servers:
    print("Looking at server : ", server)

server = {
   "name" : "Test",
   "ip"  : "192.168.100.100",
   "port" : 8096,
   "status" : "online"
}

print(server["name"])    
print(server["ip"])
print(server["status"])

counter = 1

while counter <= 5:
    print(counter)
    counter += 1