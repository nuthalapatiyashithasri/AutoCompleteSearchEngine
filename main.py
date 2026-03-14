from search_engine import SearchEngine

engine = SearchEngine()

# load dataset
engine.load_words("data/words.txt")

while True:

    prefix = input("\nEnter search word: ")

    suggestions = engine.get_suggestions(prefix)

    print("\nSuggestions:")

    for word in suggestions:
        print(word)