from flask import Flask, render_template, request
from search import search_index

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html") # display home template  

@app.route("/search")
# search for the query using the index and then render the search result template to display the results 
def search():
    query = request.args.get("q", "").strip()

    if not query:
        results = []
    else:
        results = search_index(query) 

    return render_template(
        "search_results.html",
        query=query,
        results=results
    )

if __name__ == "__main__":
    app.run(debug=True)