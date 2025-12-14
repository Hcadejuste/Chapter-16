from pathlib import Path
import matplotlib.pyplot as plt
from datetime import datetime
import csv

path = Path("weather_data/death_valley_2021_simple.csv")

lines = path.read_text(encoding = 'utf-8').splitlines()

reader = csv.reader(lines)
header_row = next(reader)

# Extract the hight temperature

dates, highs, lows = [], [], []
for row in reader:
    current_date  = datetime.strptime(row[2], " %Y-%m-%d" )
    try: 
         high = int(row[3])
         low = int(row[4])
    except ValueError:
         print(f"Missing date for {current_date} ")     

    else:     


        
        dates.append(current_date)
        highs.append(high)
        lows.append(low)



# Plot the high temperature

plt.style.use('seaborn-v0-8')
fig, ax = plt.subplots()
ax.plot(dates, highs, color = 'red', alpha = 0.5)
ax.plot(dates, lows, color = 'blue', alpha = 0.5)
ax.fill_between(dates, highs,lows, facecolor = 'bleu', alpha = 0.1 )


# Format plot

ax.set_title("Daily High and low Temperature, 2021\n Deatht Valley CA", fontsize = 20)
ax.set_xlabel('', fontsize = 16)




  