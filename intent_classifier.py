def detect_intent(query: str) -> str:

    query = query.lower()

    # Aggregation keywords
    if any(word in query for word in 
           ["total", "sum", "average", "avg", "count", "maximum", "minimum"]):
        return "AGGREGATION"

    # Comparison keywords
    if any(word in query for word in 
           ["compare", "trend", "over time", "growth", "difference"]):
        return "COMPARISON"

    # Filter keywords
    if any(word in query for word in 
           ["where", "greater", "less", "above", "below"]):
        return "FILTER"

    return "RETRIEVAL"


if __name__ == "__main__":
    while True:
        q = input("Enter query: ")
        print("Intent:", detect_intent(q))