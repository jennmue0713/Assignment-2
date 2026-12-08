#Crawl (=get and parse) all HTML pages on a certain server 
# that can directly or indirectly be reached from a start URL by following links on the pages.
# Do not follow links to URLs on other servers and only process HTML responses.
#Test the crawler with a simple website,  e.g., https://info.cern.ch/hypertext/WWW/TheProject.html

import requests
from bs4 import BeautifulSoup
from urllib.parse import urldefrag, urljoin, urlparse

# where to start crawling
root = "http://info.cern.ch/hypertext/WWW/TheProject.html"
#"https://www.uni-osnabrueck.de/fb8/en/ikw"

agenda = [root] # what to crawl next
visited = set() # remember which pages have already been crawled
pages = [] # store the pages that have been crawled
max_pages = 15 # maximum number of pages to crawl



# Define Helper functions
# get page and check if it works and is HTML
def get_response(url): 
    try: 
        r = requests.get(
                url,
                headers={"User-Agent": "AIWebPageCheck/1.0"},
                timeout=15,
            )
        
        # Check the status code and skip if not 200 OK
        print("Get", r.status_code, r.url)
        if r.status_code != 200:
            return None
       
        # Check if the page is HTML and skip if not 
        content_type = r.headers.get("Content-Type", "")
        content_type = content_type.split(";")[0].strip().lower()  #strip and lower case the text such that "TEXT/HTML" also matches
        if content_type != "text/html":
            print("Skipping non-HTML page:", r.url)
            return None 

        return r # return the response if everything is correct

    except requests.exceptions.RequestException as e:
        print("Error fetching page:", e)
        return None


# extract links from the page and add them to the agenda
def extract_links(r, root, agenda, visited):  
     # Parse the page and find all links
    soup = BeautifulSoup(r.content, "html.parser")
    root_host = urlparse(root).netloc
    for link in soup.select("a[href]"):     #select websites with certain elements
        # Get the absolute URL of the link, and remove any fragment (the part after #)
        target, _ = urldefrag(urljoin(r.url, link["href"]))
        
        if (urlparse(target).netloc == root_host):
            if target not in visited and target not in agenda:
                agenda.append(target)


#simple_index = {} #initialize the dictionary for the index

while agenda and len(visited) < max_pages:
    url = agenda.pop() #get next URL to crawl from the agenda  

    if url in visited:
        continue  #skip if already visited

    visited.add(url) # mark the URL as visited
    
    # Get the page
    r = get_response(url)
    
    if r is None:
        continue

    extract_links(r, root, agenda, visited) #extract links from the page and add them to the agenda

    print(len(agenda))
    print(len(visited))

   

#Build an in-memory index from the HTML text content found.
#The most straightforward index is a dictionary with words as keys and lists of URLs that refer to pages that include the word.
#Add a function 'search' that takes a list of words as a parameter and returns (by using the index) a list of links to all pages that contain all the words from the list.
