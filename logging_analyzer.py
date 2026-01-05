file = open("website/sample_logs.txt", "r")
lines = file.readlines()
print(lines)
file.close()
failed_count = 0

for line in lines:
    if 'failed login' in line:
        print(line)
        failed_count += 1
        print(f"Total failed logins: {failed_count}")