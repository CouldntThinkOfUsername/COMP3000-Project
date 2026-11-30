#######################################################################
#                                                                     #
#   Basic Web Scraper with http requests -- Jamie Woodacre - v0.2    #
#                                                                     #
#######################################################################

## TO DO 
# add file output and then implement NLP with spaCy


# requests library is used to make HTTP requests
import requests
import os

#url and filename for output // testing with example.com and []
url = "https://www.example.com" 
url_filename = url.replace("https://", "").replace("http://", "").replace("/", "_")

#file path for output // for testing - desktop/3000
out_path = os.path.join(os.path.expanduser("~"), "Desktop", "3000")

#Create simple GET requests to parse OSINT 
response = requests.get(url, timeout=10) 

#file output
with open(os.path.join(out_path, f"{url_filename}.txt"), "w") as out_file:
    out_file.write(response.text)

#debug output
print(response.text[:1000])

#debug to show where the file is saved
print(f"Output saved to: {out_path}")