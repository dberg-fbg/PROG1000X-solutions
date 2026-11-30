import datetime

today = datetime.datetime.now()
today_date = today.date()
today_time = today.time()

today_time_str = str(today_time)
index_dot = today_time_str.find(".")

print(f"Dagens datum: {today_date}")
print(f"Klockan är: {today_time_str[0:index_dot]}")
