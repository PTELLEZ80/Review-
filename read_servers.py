file = open("server.txt", "r")

for line in file:
    print(line.strip())

file.close()

with open("server.txt", "r") as file :
    for line in file:
        server_name = line.strip()
        print ("server Detected ", server_name)

