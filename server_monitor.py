servers = [
    {"name": "Ubuntu", "status": "online"},
    {"name": "Windows", "status": "online"},
    {"name": "Jellyfin", "status": "offline"},
    {"name": "ZeusFlix", "status": "online"},
    {"name": "Mac", "status": "offline"}
]

online_count = 0

for server in servers:

    print(server["name"], server["status"])

    # Add your code here to count online servers
    if server["status"] == "online":
        online_count += 1

print("Online servers:", online_count)