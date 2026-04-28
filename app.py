# Simple RAG-like Search System (Improved Version)

def search_answer(data, question):
    question = question.lower()
    results = []

    for line in data:
        if any(word in line.lower() for word in question.split()):
            results.append(line)

    return results


# Knowledge base
data = [
    "Python is used for AI",
    "Java is used for enterprise applications",
    "HTML is used for web development",
    "SQL is used for databases"
]

# User input
question = input("Ask: ")

# Get results
matches = search_answer(data, question)

# Display output
if not matches:
    print("No answer found")
else:
    print("Best answer:", matches[0])
    print("Total matches:", len(matches))


