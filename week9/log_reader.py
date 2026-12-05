error_count = 0
warning_count = 0
info_count = 0

def color(string:str, n:int="0B,1R,2GR,3Y,4BL,5P,6C,7W"):
    return f"\033[3{n}m{str(string)}\033[0m"

lines = 0

with open('week9/server.log') as file:
    reader = file.readline()
    # print(reader)
    first_hour = int(reader[11] + reader[12])
    # print(first)
    hours_dict = {
        first_hour: 0
}
# #debug
# print(first_hour + 1)
# print(hours_dict[first_hour] + 1)

with open('week9/server.log') as file:
    reader = file.readlines()
    for line in reader:
        # print(line)
        lines += 1
        # hour position
        this_hour = int(line[11] + line[12])
        if this_hour not in hours_dict:
            first_hour = this_hour
            #debug
            print(color(f"found a new hour: {this_hour}", 5))
            print(f"changed first_hour variable to {first_hour}")
            hours_dict[this_hour] = 0
        if "ERROR" in line:
            error_count += 1
            hours_dict[this_hour] += 1
        if "WARNING" in line:
            warning_count += 1
        if "INFO" in line:
            info_count += 1

print(color("LOG FILE REPORT", 3))
print("===============")
print(f"{color("INFO", 6)} {color(f"{info_count}", 2)}")
print(f"{color("WARNING", 5)} {color(f"{warning_count}", 2)}")
print(f"{color("ERROR", 1)} {color(f"{error_count}", 2)}")
print("===============")
print(f"Errors Per Hour:")
#i wanted variable as line but i used that before so its l abbreviate
for hour in hours_dict:
    print(f"Hour {hour}: {color(f"{hours_dict[hour]}", 1)}")