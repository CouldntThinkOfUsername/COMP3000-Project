#######################################################################
#                                                                     #
#   Basic Web Scraper with http requests -- Jamie Woodacre - v0.1     #
#                                                                     #
#######################################################################


# requests library is used to make HTTP requests
import requests

url = "" 

#Create simple GET requests to parse OSINT 
response = requests.get(url, timeout=10) 

#debug output
print(response.text[:1000])