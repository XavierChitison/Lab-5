"""
Program name: Lab5_xavierchitison-2.py
Author: Xavier Chitison
Date: December 4, 2026
Purpose: Read global fire data from a CSV file and display the locations
and brightness of fires on an interactive world map.

Starter code: No starter code was used.
References: Course assignment directions and example images, and Plotly's
scatter map documentation (https://plotly.com/python/scatter-plots-on-maps/).
AI assistance: OpenAI Codex wrote and tested the program using the supplied
assignment directions, dataset, and visual examples.
"""

import csv
from datetime import date
from itertools import islice
from math import isfinite
from pathlib import Path

import plotly.express as ex
from plotly.graph_objects import Figure, Scattergeo


# Find the dataset next to this program.
lab_folder = Path(__file__).resolve().parent
csv_path = lab_folder / "world_fires_1_day.csv"

with csv_path.open(encoding="utf-8-sig", newline="") as fire_file:
    reader = csv.reader(fire_file)
    header = next(reader)

    # Find the four columns by name.
    longitude_index = header.index("longitude")
    latitude_index = header.index("latitude")
    brightness_index = header.index("brightness")
    date_index = header.index("acq_date")

    longitudes = []
    latitudes = []
    brightness_values = []
    dates = []

    # Count every data row toward the limit, even when a row is skipped.
    for row in islice(reader, 1000):
        try:
            longitude = float(row[longitude_index])
            latitude = float(row[latitude_index])
            brightness = float(row[brightness_index])
            acquisition_date = row[date_index].strip()
            date.fromisoformat(acquisition_date)

            if not (-180 <= longitude <= 180 and -90 <= latitude <= 90):
                raise ValueError("Coordinates are outside the world map.")
            if not isfinite(brightness):
                raise ValueError("Brightness must be a finite number.")
        except (ValueError, IndexError):
            continue
        else:
            longitudes.append(longitude)
            latitudes.append(latitude)
            brightness_values.append(brightness)
            dates.append(acquisition_date)


# Plot the fire locations on a light world map.
# Match the example's red, purple, and blue brightness scale.
brightness_scale = ex.colors.make_colorscale(["#ff0000", "#800080", "#0000ff"])
fire_markers = Scattergeo(
    lon=longitudes,
    lat=latitudes,
    mode="markers",
    text=dates,
    hovertemplate="Latitude: %{lat:.3f}<br>Longitude: %{lon:.3f}"
    "<br>Acquired: %{text}<extra></extra>",
    marker=dict(
        size=10,
        opacity=0.85,
        line=dict(color="white", width=0.7),
        color=brightness_values,
        colorscale=brightness_scale,
        showscale=True,
        colorbar=dict(title="Brightness"),
    ),
)
figure = Figure(data=fire_markers)
figure.update_layout(
    title="Global Fires",
    paper_bgcolor="white",
    dragmode="pan",
)
figure.update_geos(
    projection_type="equirectangular",
    projection_rotation_lon=0,
    center=dict(lon=0, lat=0),
    showland=True,
    landcolor="#e5ecf6",
    showcoastlines=True,
    coastlinecolor="#777777",
    showlakes=True,
    lakecolor="white",
    bgcolor="white",
)

# Save the map next to the program. Plotly loads the world outlines online.
figure.write_html(
    lab_folder / "global_fires.html",
    config={"scrollZoom": True},
    div_id="global-fires-map",
)
