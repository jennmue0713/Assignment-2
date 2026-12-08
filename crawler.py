#Crawl (=get and parse) all HTML pages on a certain server 
# that can directly or indirectly be reached from a start URL by following links on the pages.
# Do not follow links to URLs on other servers and only process HTML responses.
#Test the crawler with a simple website,  e.g., https://info.cern.ch/hypertext/WWW/TheProject.html

import requests
from bs4 import BeautifulSoup
from urllib.parse import urldefrag, urljoin, urlparse
from whoosh.index import create_in
from whoosh.fields import *
from whoosh.analysis import StemmingAnalyzer

# where to start crawling
root = "http://info.cern.ch/hypertext/WWW/TheProject.html"
#"https://www.uni-osnabrueck.de/fb8/en/ikw"

agenda = [root] # what to crawl next
visited = set() # remember which pages have already been crawled
visited_pages = 0
max_pages = 100 # maximum number of pages to crawl

# Initialize the index  
schema = Schema(url = ID(stored=True), title=TEXT(stored=True, field_boost = 3.0, analyzer = StemmingAnalyzer()), content=TEXT (stored =True, analyzer = StemmingAnalyzer())) #give more weight to a word being in the title than in the content
ix = create_in("indexdirectory", schema)
writer = ix.writer()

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


try: 
    while agenda and visited_pages < max_pages:
        url = agenda.pop() #get next URL to crawl from the agenda  

        if url in visited:
            continue  #skip if already visited

        visited.add(url) # mark the URL as visited
        
        # Get the page
        r = get_response(url)
        
        if r is None:
            continue

        extract_links(r, root, agenda, visited) #extract links from the page and add them to the agenda

        #parse the current page 
        soup = BeautifulSoup(r.content, "html.parser")

        #clean the body of unwanted tags 
        for tag in soup(["script", "style"]):
            tag.decompose()  #remove the tag from the tree

        title = soup.title.get_text(strip=True) if soup.title else ""

        content = soup.body.get_text(strip=True, separator = " ") if soup.body else ""


        writer.add_document(url=url, title=title, content=content) #add the page to the index
        visited_pages += 1

        #for debugging  
        print(f"Length of agenda: {len(agenda)}")
        print(f"Number of visited pages: {visited_pages}")
        
finally: 
    writer.commit() #commit the changes to the index when loop is finished or crashed


#Build an in-memory index from the HTML text content found.
#The most straightforward index is a dictionary with words as keys and lists of URLs that refer to pages that include the word.
#Add a function 'search' that takes a list of words as a parameter and returns (by using the index) a list of links to all pages that contain all the words from the list.
print(f"Number of documents in index: {ix.doc_count()}")