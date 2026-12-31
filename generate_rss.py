import os
import requests
import xml.etree.ElementTree as ET
from email.utils import formatdate
from datetime import datetime

API_KEY = os.environ.get("OTX_API_KEY")

if not API_KEY:
    raise Exception("OTX_API_KEY not found")

headers = {
    "X-OTX-API-KEY": API_KEY
}

response = requests.get(
    "https://otx.alienvault.com/api/v1/pulses/my",
    headers=headers
)

response.raise_for_status()

data = response.json()

rss = ET.Element("rss")
rss.set("version", "2.0")

channel = ET.SubElement(rss, "channel")

ET.SubElement(channel, "title").text = "TechniGRL OTX Threat Intelligence Feed"
ET.SubElement(channel, "link").text = "https://otx.alienvault.com"
ET.SubElement(channel, "description").text = (
    "Recent OTX Pulses published by Easter1751"
)

for pulse in data["results"]:

    item = ET.SubElement(channel, "item")

    ET.SubElement(item, "title").text = pulse["name"]

    ET.SubElement(
        item,
        "link"
    ).text = f"https://otx.alienvault.com/pulse/{pulse['id']}"

    ET.SubElement(
        item,
        "guid"
    ).text = pulse["id"]

    description = f"""
{pulse.get('description', '')}

IOC Count: {pulse.get('indicator_count', 0)}
TLP: {pulse.get('TLP', 'Unknown')}
Adversary: {pulse.get('adversary', 'N/A')}
"""

    ET.SubElement(item, "description").text = description

    modified = pulse.get("modified")

    if modified:
        ET.SubElement(item, "pubDate").text = modified

tree = ET.ElementTree(rss)

with open("feed.xml", "wb") as f:
    tree.write(
        f,
        encoding="utf-8",
        xml_declaration=True
    )

print("RSS feed generated successfully.")
