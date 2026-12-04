error_count = 0
warning_count = 0
info_count = 0

def color(string:str, n:int):
    return f"\033[3{n}m{str(string)}\033[0m"

with open('week9/server.log') as file:
    reader = file.readlines()
    for line in reader:
        # print(line)
        if "ERROR" in line:
            error_count += 1
        if "WARNING" in line:
            warning_count += 1
        if "INFO" in line:
            info_count += 1
    print(color("LOG FILE REPORT", 3))
    print("===============")
    print(f"INFO {info_count}")
    print(f"WARNING {warning_count}")
    print(f"ERROR {error_count}")
    print("===============")
