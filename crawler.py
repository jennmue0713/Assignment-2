#Crawl (=get and parse) all HTML pages on a certain server 
# that can directly or indirectly be reached from a start URL by following links on the pages.
# Do not follow links to URLs on other servers and only process HTML responses.
#Test the crawler with a simple website,  e.g., https://info.cern.ch/hypertext/WWW/TheProject.html

import requests
from bs4 import BeautifulSoup
from urllib.parse import urldefrag, urljoin

# where to start crawling
root = "https://www.uni-osnabrueck.de/fb8/en/ikw"
#root = "https://zfh.uni-osnabrueck.de"

agenda = [root] # what to crawl next

simple_index = {} #initialize the dictionary for the index



while agenda:
    url = agenda.pop()

    # Get the page
    r = requests.get(
        url,
        headers={"User-Agent": "AIWebPageCheck/1.0"},
        timeout=15,
    )

    # Check the status code and skip if not 200 OK
    print("Get", r.status_code, r.url)
    if r.status_code != 200:
        continue

    # Parse the page and find all links
    soup = BeautifulSoup(r.content, "html.parser")
    for link in soup.select("a[href]"):     #select websites with certain elements

        # Get the absolute URL of the link, and remove any fragment (the part after #)
        target, _ = urldefrag(urljoin(r.url, link["href"]))
        if (target == root or target.startswith(root + "/")):
            print("Found ", target)

#Build an in-memory index from the HTML text content found.
#The most straightforward index is a dictionary with words as keys and lists of URLs that refer to pages that include the word.
#Add a function 'search' that takes a list of words as a parameter and returns (by using the index) a list of links to all pages that contain all the words from the list.
#Test the functionality.
    text_current_website = soup.get_text()

    for word in text_current_website.split():
        if word not in simple_index: 
            simple_index[word] = []
            simple_index[word].append(url)
        else: 
            simple_index[word].append(url)


print(simple_index)


#def search(words): 
    