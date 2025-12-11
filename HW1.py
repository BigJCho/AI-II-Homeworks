from collections import defaultdict
import os
import random
import re

def recurse(word, length, probabilities):
    if length == 0:
        return ''
    # This compares via max using the values associated with the words, but returns the word
    #next_word = max(probabilities[word], key=probabilities[word].get)
    # This uses weighted selection
    next_word = random.choices(
    population=list(probabilities[word].keys()),
    weights=list(probabilities[word].values()),
    k=1
    )[0]
    return word + ' ' + recurse(next_word, length - 1, probabilities)

# Go through every file in Gutenberg that is .txt
def walk_through(root_folder):
    for root, dirs, files in os.walk(root_folder):
        for filename in files:
            if filename.lower().endswith('.txt'):
                full_path = os.path.join(root, filename)
                try:
                    with open(full_path, 'r', encoding='utf-8', errors='ignore') as f:
                        text = f.read()
                        yield text
                except Exception as e:
                    print(f'Could not read {full_path}: {e}')

# Trying to get fancier to improve. 
# Nested default dictionary in the format Word : {Following Word: Frequency}
root = 'D:\\'
dict = defaultdict(lambda: defaultdict(int))

# Calculate frequencies
for text in walk_through(root):
    t = text.lower()
    words = re.split(r"[^a-zA-Z0-9']+", t)
    for i in range(len(words)-1):
        dict[words[i]][words[i+1]] += 1

# Convert to probabilities
probabilities = {
    word: {nextword: count / sum(next_words.values()) for nextword, count in next_words.items()}
    for word, next_words in dict.items()
}

# Random starting word and hard coded sequence length
start_word = random.choice(list(probabilities.keys()))
seq_length = 99

print(recurse(start_word, seq_length, probabilities))
