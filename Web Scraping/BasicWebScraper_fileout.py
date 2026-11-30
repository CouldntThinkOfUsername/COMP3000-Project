#######################################################################
#                                                                     #
#   Basic Web Scraper -- Jamie Woodacre - v0.3                        #
#                                                                     #
#######################################################################

## TO DO 
# implement NLP with spaCy


#libs
import json
from bs4 import BeautifulSoup
import re
import requests
import os

#url and filename for output // testing with example.com and [                   ]
url = "https://example.com" 
url_filename = re.sub(r"[^\w.-]", "_", url.replace("https://", "").replace("http://", ""))


#file path for output // for testing - desktop/3000
out_path = os.path.join(os.path.expanduser("~"), "Desktop", "3000")
os.makedirs(out_path, exist_ok=True)


#Create simple GET requests to parse OSINT 
headers = {"User-Agent": "Mozilla/5.0 (compatible; simple-scraper/0.4)"}
response = requests.get(url, headers=headers, timeout=10) 
response.raise_for_status()


## taking important parts instead of the whole page to avoid unnecessary data and improve performance

#parse the HTML and strip non-content tags
soup = BeautifulSoup(response.text, "html.parser")
for tag in soup(["script", "style", "noscript"]):
    tag.decompose()

#extract specifics instead of the whole page
meta = soup.find("meta", attrs={"name": "description"})

data = {
    "url": url,
    "title": soup.title.get_text(strip=True) if soup.title else None,
    "meta_description": meta.get("content") if meta else None,
    "headings": [h.get_text(strip=True) for h in soup.select("h1, h2, h3")],
    "paragraphs": [p.get_text(strip=True) for p in soup.select("p") if p.get_text(strip=True)],
    "links": [a["href"] for a in soup.select("a[href]")],
    "emails": sorted(set(re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]+", soup.get_text()))),
}

#using json so it's easy for NLP later down the line
file_path = os.path.join(out_path, f"{url_filename}.json")
with open(file_path, "w", encoding="utf-8") as out_file:
    json.dump(data, out_file, indent=2, ensure_ascii=False)

#debug output
print(json.dumps(data, indent=2, ensure_ascii=False)[:1000])

#debug to show where the file is saved
print(f"Output saved to: {file_path}")