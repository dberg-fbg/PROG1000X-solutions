a = " Erik Andersson 990314-2714 "
a = a.strip()
i = a.rfind(" ") + 1
j = a.find("-")

b = f"{a[i+4:j]}/{a[i+2:i+4]}"

print(b) 
