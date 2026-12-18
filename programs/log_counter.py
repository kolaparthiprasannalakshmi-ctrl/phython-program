
# Create a sample log file
with open("server.log", "w") as f:
    f.write("ERROR: Database failed\n")
    f.write("WARNING: Low memory\n")
    f.write("FAILED LOGIN: User 1\n")
    f.write("ERROR: Server timeout\n")
    f.write("FAILED LOGIN: User 2\n")
    f.write("FAILED LOGIN: User 3\n")

# Count keywords
keywords = ["ERROR", "WARNING", "FAILED LOGIN"]

counts = {k: 0 for k in keywords}

with open("server.log", "r") as f:
    for line in f:
        for k in keywords:
            if k in line:
                counts[k] += 1

# Display results
for k, n in counts.items():
    print(k, ":", n)

if counts["FAILED LOGIN"] >= 3:
    print("ALERT: Possible brute-force attack")
