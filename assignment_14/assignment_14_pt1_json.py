# -*- coding: utf-8 -*-
"""
Created on Sun Nov 22 20:47:22 2026

@author: indig
"""
"""
CIS 206 - Fall 2026

Assignment 14 - Ryne McCormick

JSON is a whole new way for me to think about what I can do with Python, and further incorporates what I'm studying elsewhere in database work.
I enjoy the compactness of JSON but it compacts a lot of code that makes it easier for me to understand what I'm looking at right now, though
I am sure that will change as I get more comfortable using JSON and XML.
"""

import json, requests, time
from datetime import date
# imports libraries to allow program to work. JSON creates JSON files, time allows for pauses, requests is used to send requests

headers = {"User-Agent": "MyTopArticles/1.0 (sample@example.com)"}  # header dictionary for info required by wikimedia
results = {}    # new dictionary waiting for results

y, m = date.today().year, date.today().month     # current month and year
for _ in range(12):     # do the loop 12 times
    m -= 1  # go back one month
    if m == 0:  # once month hits 0, month becomes 12 and year goes down by 1
        y, m = y - 1, 12
    url = f"https://wikimedia.org/api/rest_v1/metrics/pageviews/top/en.wikipedia.org/all-access/{y}/{m:02d}/all-days"   # url address for taking the whole month using all-days, formatted for two digit months
    r = requests.get(url, headers=headers)  # creates a response to a request as r
    r.raise_for_status()    # did the request work, error checking
    results[f"{y}-{m:02d}"] = r.json()["items"][0]["articles"]  # converts r into the blank dictionary using items list and articles list, stored under that months tag
    time.sleep(0.5)     # pauses requests to not overload the API

with open("top_articles.json", "w") as f:   # opens and closes file after it is used
    json.dump(results, f, indent=2)     # dumps the results dictionary into the file f created above, with two line spacing to be legible