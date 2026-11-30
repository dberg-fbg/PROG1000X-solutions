time_1 = input("Mata in ett klockslag (tt:mm): ")
time_2 = input("Mata in ett klockslag (tt:mm): ")

min1_since_start = int(time_1[:2]) * 60 + int(time_1[3:])
min2_since_start = int(time_2[:2]) * 60 + int(time_2[3:])

print(f"det är {abs(min2_since_start - min1_since_start)} minuter mellan klockslagen")


