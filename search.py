from whoosh import index
from whoosh.qparser import QueryParser

#retrieve the index  
def search_index(query_text):
    search_result = []
    
    if query_text.strip() == "":
        return []
    
    ix = index.open_dir("indexdirectory") 

    with ix.searcher() as searcher:
        # find entries with the entered query text
        query = QueryParser("content", ix.schema).parse(query_text)
        results = searcher.search(query, limit= 40)
        for r in results:
            search_result.append( {"title": r["title"], "url": r["url"]})
    return search_result
        