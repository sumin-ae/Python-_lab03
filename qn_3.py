# Input sentence
sentence = input("Enter a sentence: ")

# Convert sentence into list of words
words = sentence.split()

# Lists to store unique words and their counts
unique_words = []
counts = []

# Count frequency manually
for word in words:
    if word in unique_words:
        index = unique_words.index(word)
        counts[index] += 1
    else:
        unique_words.append(word)
        counts.append(1)

# Output
print("\nWord frequencies:")
for i in range(len(unique_words)):
    print(f"{unique_words[i]}: {counts[i]}")
