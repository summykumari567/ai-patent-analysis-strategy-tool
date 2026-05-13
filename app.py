from patent_search import search_patents
from infringement_checker import check_infringement
from claim_generator import generate_claims
import json

def main():
    print("=== AI Patent Analysis & Strategy Tool ===")

    invention = input("Enter invention idea: ")

    with open("patents.json", "r") as file:
        patent_db = json.load(file)

    patents = search_patents(invention, patent_db)

    infringement_risk = check_infringement(patents)

    claims = generate_claims(invention)

    print("\n=== Patent Search Results ===")
    print(patents)

    print("\n=== Infringement Risk ===")
    print(infringement_risk)

    print("\n=== Suggested Patent Claims ===")
    print(claims)

if __name__ == "__main__":
    main()