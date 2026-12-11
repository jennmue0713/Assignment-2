from flask import Flask, render_template, request
from search import search_index

app = Flask(__name__) 

# define the homepage route and display the home template 
@app.route("/")
def home():
    return render_template("home.html") # display home template with search form


# define the search route and handle the search query
@app.route("/search")

def search():
    query = request.args.get("q", "").strip()

    # check whether the user entered a query  
    if not query:
        results = []
    else:
        results = search_index(query) # search for the query using the index

    # render the search result template to display the results
    return render_template(
        "search_results.html",
        query=query,
        results=results
    )

if __name__ == "__main__":
    app.run(debug=True)