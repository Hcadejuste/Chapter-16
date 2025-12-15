from pathlib import Path
import matplotlib.pyplot as plt
import csv
from datetime import datetime



path  = Path('lab_16_data/OHUR.csv')
lines = path.read_text(encoding = 'utf-8').splitlines()
reader = csv.reader(lines)
header = next(reader)



# Assuming header is Date and OHUR
dates, rates = [], []

for row in reader:
    try: 
        date = datetime.strptime(row[0], '%Y-%m-%d')
        rate = float(row[1])
        dates.append(date)
        rates.append(rate)
    except ValueError:
        continue

plt.style.use("seaborn-v0_8")
fig, ax = plt.subplots()   
ax.plot(dates, rates, color = 'red')
ax.set_title("OHIO Employment(by Month): 1076-2022 ", fontsize = 20)
ax.set_xlabel("Date")
ax.set_xlabel("UnempRate")


plt.show()




 