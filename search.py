from whoosh import index, highlight
from whoosh.qparser import QueryParser

#search function to find results from the index based on the query text
def search_index(query_text):
    search_result = []
    
    if query_text.strip() == "":    # if the query text is empty, return an empty list
        return []
    
    #retrieve the index from the directory
    ix = index.open_dir("indexdirectory") 

    with ix.searcher() as searcher:
        # find entries with the entered query text
        query = QueryParser("content", ix.schema).parse(query_text)
        results = searcher.search(query, limit= 40) #display a maximum of 40 results

        results.formatter = highlight.UppercaseFormatter() # in the teaser text, the query text is highlighted with uppercase letters
        results.fragmenter = highlight.ContextFragmenter(maxchars=250, surround=90) # show the query text in its context on the page
        for r in results:
            #for every result, create a dictionary with title, url and teaser to be displayed  
            search_result.append( {"title": r["title"], "url": r["url"], "teaser": r.highlights("content", top=1)} )
    return search_result
        