logs = ["user:admin:fail", "user:lucas:success", "user:admin:fail", "user:admin:fail", "user:lucas:fail"]

stats = {}
blacklist = []

for log in logs:
    part = log.split(":")
    user_name = part[1]
    statut = part[2]

    if statut == "fail":
        stats[user_name] = stats.get(user_name, 0) + 1

        if stats[user_name] >= 3 and user_name not in blacklist:
            blacklist.append(user_name)


print("Stats :", stats)
print("Blacklist :", blacklist)
