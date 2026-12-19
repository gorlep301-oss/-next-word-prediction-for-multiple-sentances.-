
sentences = [
    "I love machine learning",
    "I love Python programming",
    "Machine learning is interesting",
    "Python is easy to learn"
]

word = input("Enter a sentence: ").lower()

found = False

for s in sentences:
    words = s.lower().split()
    
    if word.split()[-1] in words:
        index = words.index(word.split()[-1])
        
        if index + 1 < len(words):
            print("Next word:", words[index + 1])
            found = True
            break

if not found:
    print("Next word not found")
()