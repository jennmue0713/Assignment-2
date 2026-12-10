AI and the Web - Assignment 2: Build a Search Engine 
By Luise Punnsmann and Jenna Müller 

Needed Files: 
- requirements.txt 
- crawler.py (includes index)
- search.py 
- search_engine_app.py 
- indexdirectory (folder needed for the index)
- templates: (folder with html files)
    - home.html
    - search_results.html 
- README.txt 


Code Explanations: (for more details please look at the comments directly in the code)

We decided to go with the website of the ikw ("https://www.uni-osnabrueck.de/fb8/en/ikw") to use as demonstration for our search engine 

Crawler and Index: crawler.py
When we created the crawler we orientied ourselves on the provided demo files but added a few improvements. 
We decided to use the ikw website ("https://www.uni-osnabrueck.de/fb8/en/ikw") as root for the demonstration of our search engine. 

At the beginning we initialized needed variables like the agenda, visited (set()) and added visited_pages (int) and max_pages to set a limit of how many pages should be crawled and used for the index. 
We initialized the index and improved its schema by adding a field_boost to the title and a StemmingAnalyzer to both the title and content in order to improve the search results. 

For the crawling mechanism we used a main loop and predefined two helper functions beforehand such that the code in the loop itself would not get too cluttered.
get_response(url) first checks if the given page has a status of 200 and if it is of type HTML. If the page fulfills these conditions the method returns its response.
extract_links() extracts the links from the page and adds them to the agenda when the link is on the same server as the root url and if it is not yet in visited and in the agenda. 
The main loop is repeated until a total of 100 pages were crawled and their information added to the index. 
The loop takes the last link of the agenda checks if it is new, gets the page response and extract its links. 
Then the page is parsed and its content cleaned by removing unwanted tags (script, style) and making sure to use "" if a title or body might not exist for a page. 
The extracted information (url, title, content) are then added to the index. Finally the changes made to the index are commit and saved. 


Query Parser and Search: search.py
Here we defined the search function that allows us to find results from the index based on the user entered query text. 
First we made sure when no query was entered, an empty list would be returned and no error. 
Then we retrieved the index we created earlier with the crawler from the directory. 
The searcher provided by the whoosh library then looks through all the index entries to find fitting results to the entered query, that was parsed beforehand.
If it found a result then the title, url, and teaser of the page should be saved to be displayed later.  
We decided that it would be enough to show the first 40 results of the search if there were more. 
To nicely display the results, we used a formatter that makes the query be highlighted with uppercase letters in the teaser text and a fragmenter such that the teaser shows the context in which the query is used on the page. 


User Frontend: search_engine_app.py, home.html, search_results.html
We used the flask library to create our user frontend for the search engine with two pages: "/" as the home page and "/search" as the search_results page. 
When the user enters a query the search function from search.py is executed on it and the user is forwarded to the search_results page where the results are displayed. 
For each result the title is displayed as an embedded link, followed by the full URL and a teaser text that shows the query in uppercase letters in the context where it appears on the page. 
To make the UI a little bit prettier we changed the background color of the pages and changed the font of the text as well. 

