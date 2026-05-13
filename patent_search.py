def search_patents(invention, patent_db):

    results = []

    for patent in patent_db["patents"]:

        if invention.lower() in patent["title"].lower():
            results.append(patent)

    return results