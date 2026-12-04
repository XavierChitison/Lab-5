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
