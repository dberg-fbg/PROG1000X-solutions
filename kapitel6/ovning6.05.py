import math
tal = [float(e) for e in input("Mata in dina tal: ").split()] 

mean = sum(tal) / len(tal) 
squared_sum = 0
for x in tal:
    squared_sum += (x - mean) ** 2

sigma = math.sqrt(1 / len(tal) * squared_sum)
