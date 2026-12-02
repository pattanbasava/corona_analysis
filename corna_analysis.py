import numpy as np
import matplotlib.pyplot as plt
import datetime
import pandas as pd
from datetime import date, time, timezone
import folium
import json
df = pd.read_csv(
    r"C:\Users\patta\AppData\Local\Packages\5319275A.WhatsAppDesktop_cv1g1gvanyjgm\LocalState\sessions\CFDE9A50126C53BB8CE8261B8620CFD7F563707E\transfers\2026-49\covid-vaccination-doses-per-capita.csv"
)
df.info()
print(df.columns)
df['Date'] = pd.to_datetime(df['Day'])
df.set_index('Date', inplace=True)
df.drop(['Day'], axis=1, inplace=True)
print(df.head())
print(len(df['Entity'].unique()))
covid_c = df.groupby(['Entity'])
for key, group in covid_c:
    print('key:', key)
    print('+number:', len(group))
    print(group.head())
    print('\n')
df = df.sort_index()
column = 'Cumulative COVID-19 vaccinations per 100 people'
result = df.groupby('Entity')[column].max()
print(result)
covid_map = folium.Map(
    location=[37.259475, -122.102],
    zoom_start=3
)
covid_map
marker_map = folium.Map(
    location=[45.372, -121.6972],
    tiles="Esri.WorldStreetMap"
)
folium.Marker(
    location=[45.3288, -121.6625],
    popup="Mt. Hood Meadows",
    icon=folium.Icon(icon="cloud")
).add_to(marker_map)
folium.Marker(
    location=[45.3311, -121.7113],
    popup="Timberline Lodge",
    icon=folium.Icon(color="green")
).add_to(marker_map)
folium.CircleMarker(
    location=[45.3300, -121.6823],
    radius=10,
    popup="Circle",
    color="#3186cc",
    fill=True,
    fill_color="#3186cc"
).add_to(marker_map)
marker_map
url = (
    "https://raw.githubusercontent.com/"
    "python-visualization/folium/master/examples/data"
)
state_geo = f"{url}/us-states.json"
state_unemployment = f"{url}/us_unemployment_Oct2012.csv"
state_data = pd.read_csv(state_unemployment)
unemployment_map = folium.Map(
    location=[48, -102],
    zoom_start=3
)
folium.Choropleth(
    geo_data=state_geo,
    name="choropleth",
    data=state_data,
    columns=["State", "Unemployment"],
    key_on="feature.id",
    fill_color="YlGn",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="Unemployment Rate (%)"
).add_to(unemployment_map)
folium.LayerControl().add_to(unemployment_map)
unemployment_map
import folium
import json
center = [35.762887375145795, 84.08313219586536]
world_map = folium.Map(
    location=center,
    zoom_start=2,
    max_bounds=True,
    min_zoom=1,
    min_lat=-84,
    max_lat=84,
    min_lon=-175,
    max_lon=187
)
geo_path = "./data/world_geojson/World_Countries_Generalized.geojson"
with open(geo_path, encoding='utf-8') as file:
    json_data = json.load(file)
folium.Choropleth(
    geo_data=json_data,
    data=result.reset_index(),
    columns=["Entity", column],
    key_on="feature.properties.COUNTRY",
    fill_color="RdYlGn",
    fill_opacity=0.7,
    line_opacity=0.5,
    legend_name="COVID-19 Vaccinations per 100 People"
).add_to(world_map)
folium.LayerControl().add_to(world_map)
world_map
covid_map.save("covid_map.html")
marker_map.save("marker_map.html")
unemployment_map.save("unemployment_map.html")
world_map.save("world_covid_map.html")
print("All maps created successfully!")