
from pathlib import Path
import json
import plotly.express as px


# Read data 
path = Path('eq_data/eq_data_1_day_m1.geojson')
contents = path.read_text(encoding = 'utf-8')
all_eq_data = json.loads(contents)


# Examine all earthquakes in the datasets
all_eq_dicts = all_eq_data['features']
mags, lats, lons, eq_titles = [], [], [], []
for eq_dict in all_eq_dicts:
    mag = eq_dict['properties']['mag']
    lon = eq_dict['geometry']['coordinates'][0]
    lat = eq_dict['geometry']['coordinates'][1]
    eq_title = eq_dict['properties']['title']




    lons.append(lon)
    lats.append(lat)
    mags.append(mag)
    eq_titles.append(eq_title)

title = "Global Eearthquakes"
fig = px.scatter_geo(lat = lats, lon = lons, size = mags, title = title, color = mags, color_continuous_scale = 'Viridis'
                     ,labels = {'color': 'Magnitude'}
                     ,projection = 'natural earth'
                     , hover_name = eq_titles)   

 
fig.show()

