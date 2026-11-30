# -*- coding: utf-8 -*-
"""
Created on Sun Nov 22 22:51:27 2026

@author: indig
"""

import requests, time
import xml.etree.ElementTree as ET
from datetime import date

headers = {"User-Agent": "MyTopArticles/1.0 (sample@example.com)"}
site, access = "en.wikipedia.org", "all-access"     # store these as simple variables for ease of use

today = date.today()
y, m = today.year, today.month  # takes todays year and month as the current year and month
months = []     # empty list of past 12 months

for _ in range(12):
    m -= 1
    if m == 0:
        y, m = y - 1, 12
    months.append((y, m))   # adds year and month to list in order
months.reverse()    # reverses the order of the list

root = ET.Element("results")    # root tag results
for y, m in months:
    url = f"https://wikimedia.org/api/rest_v1/metrics/pageviews/top/{site}/{access}/{y}/{m:02d}/all-days"
    print("Requesting", url)    # visible progress
    r = requests.get(url, headers=headers)
    r.raise_for_status()    # error catching
    articles = r.json()["items"][0]["articles"]

    month_el = ET.SubElement(root, "month", name=f"{y}-{m:02d}")    # saves the month and year
    for a in articles:  # for each article in each month in the year
        article_el = ET.SubElement(month_el, "article")     # makes article tag for month
        ET.SubElement(article_el, "title").text = a["article"]      # article's title
        ET.SubElement(article_el, "views").text = str(a["views"])   # artiel view count
        ET.SubElement(article_el, "rank").text = str(a["rank"])     # article rank #
    time.sleep(0.5)     # pause for API load

tree = ET.ElementTree(root) # turns the results into a tree for structure to be saved to a new file
ET.indent(tree)     # indents so tags are all readable
tree.write("top_articles.xml", encoding="utf-8", xml_declaration=True)  # writes file and declares it an xml file

print("Saved", len(months), "months")   # finished successfully message