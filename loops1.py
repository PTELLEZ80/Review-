servers = ["Ubuntu", "Windows", "Mac"]

for server in servers:
    print("Checking server:", server)

    counter = 1

while counter <= 5:
    print("Iteration:", counter)
    counter += 1

    servers = ["Ubuntu", "Windows", "Mac"]

servers.append("Linux")

print(servers)
print(servers[0])
print(len(servers))