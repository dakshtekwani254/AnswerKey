"""
Experiment 7: Indian Airport Maps using Folium
Maps implemented:
1. Point Map (CircleMarker)
2. Cluster Map (MarkerCluster)
3. Heat Map (HeatMap)
4. Choropleth Map (State-level GeoJson structure)
5. Flow Map (Flight connections PolyLines)
Includes helper functions as highlighted in the lab notes.
"""

import os
import pandas as pd
import folium
from folium.plugins import MarkerCluster, HeatMap

CSV_PATH = "airports_india.csv"

# Load or generate representative airport coordinates
if not os.path.exists(CSV_PATH):
    print(f"'{CSV_PATH}' not found. Using representative Indian airports data...")
    sample_data = {
        "name": [
            "Indira Gandhi International Airport, Delhi",
            "Chhatrapati Shivaji Maharaj International Airport, Mumbai",
            "Kempegowda International Airport, Bengaluru",
            "Chennai International Airport, Chennai",
            "Netaji Subhash Chandra Bose International Airport, Kolkata",
            "Rajiv Gandhi International Airport, Hyderabad",
            "Cochin International Airport, Kochi",
            "Sardar Vallabhbhai Patel International Airport, Ahmedabad",
            "Jaipur International Airport, Jaipur",
            "Goa International Airport, Dabolim"
        ],
        "latitude": [28.5562, 19.0896, 13.1986, 12.9941, 22.6520, 17.2403, 10.1556, 23.0772, 26.8286, 15.3808],
        "longitude": [77.1000, 72.8656, 77.7066, 80.1709, 88.4467, 78.4294, 76.3930, 72.6347, 75.8122, 73.8314]
    }
    df = pd.DataFrame(sample_data)
else:
    df = pd.read_csv(CSV_PATH)

# ==================== HELPER FUNCTIONS ====================
def make_map(center=[20.5937, 78.9629], zoom_start=5):
    """Create and return a Folium Map centered on India."""
    return folium.Map(location=center, zoom_start=zoom_start, tiles="CartoDB positron")

def add_outline(m):
    """Add boundary indicators or outline if available."""
    pass

def add_india_outline(m):
    """Add boundary indicators or outline for India."""
    pass

def save_map(m, filename):
    """Save folium map to HTML file."""
    if not filename.endswith(".html"):
        filename += ".html"
    m.save(filename)
    print(f"Saved map: {filename}")

def shade(feature):
    """Style function for Choropleth polygon fill."""
    return {
        "fillColor": "#3186cc",
        "color": "black",
        "weight": 1,
        "fillOpacity": 0.4
    }

# 1. Point Map
m_point = make_map()
for r in df.itertuples():
    folium.CircleMarker(
        [r.latitude, r.longitude],
        radius=5,
        color="blue",
        fill=True,
        fill_opacity=0.8,
        tooltip=r.name
    ).add_to(m_point)
add_outline(m_point)
save_map(m_point, "exp7_point-map.html")

# 2. Cluster Map
cluster_map = make_map()
cluster = MarkerCluster()
for _, r in df.iterrows():
    folium.Marker(
        location=[r["latitude"], r["longitude"]],
        tooltip=r["name"]
    ).add_to(cluster)
cluster.add_to(cluster_map)
add_india_outline(cluster_map)
save_map(cluster_map, "exp7-cluster-map.html")

# 3. Heat Map
heatmap = make_map()
HeatMap(
    df[["latitude", "longitude"]].values.tolist(),
    radius=18,
    blur=12,
    min_opacity=0.4
).add_to(heatmap)
add_india_outline(heatmap)
save_map(heatmap, "exp7-heatmap.html")

# 4. Choropleth Map (Demonstration Structure)
m_choro = make_map()
# When GeoJSON file for state boundaries is supplied:
# folium.GeoJson(
#     states,
#     style_function=shade,
#     tooltip=folium.GeoJsonTooltip(fields=["NAME", "count"], aliases=["State", "Airports"])
# ).add_to(m_choro)
save_map(m_choro, "exp7-choropleth_map.html")

# 5. Flow Map
links = [
    ([28.5562, 77.1000], [19.0896, 72.8656], "blue", "Delhi -> Mumbai"),
    ([28.5562, 77.1000], [13.1986, 77.7066], "green", "Delhi -> Bengaluru"),
    ([19.0896, 72.8656], [13.1986, 77.7066], "purple", "Mumbai -> Bengaluru"),
    ([28.5562, 77.1000], [22.6520, 88.4467], "red", "Delhi -> Kolkata")
]

m_flow = make_map()
for source, destination, color, label in links:
    folium.PolyLine(
        [source, destination],
        color=color,
        weight=2.5,
        opacity=0.8,
        tooltip=label
    ).add_to(m_flow)
    folium.CircleMarker(
        destination,
        radius=4,
        color="black",
        fill=True
    ).add_to(m_flow)
add_outline(m_flow)
save_map(m_flow, "exp7_flow-map.html")
