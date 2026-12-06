ip_list = []

with open('log.txt', 'r', encoding='utf-8') as file:
    for line in file:
        ip = line.split(" ")
        get_ip = ip[0]
        ip_list.append(get_ip)
        print(get_ip)
        print(line)
        print()
    file.close()

clear_ip = []

for item in ip_list:
    if item not in clear_ip:
        clear_ip.append(item)
    else:
        continue

print(ip_list)
print(clear_ip)
