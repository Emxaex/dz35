import numpy as np

all_text = open('text.txt',encoding='utf-8').read()

container = all_text.split()

def make_pairs(all_text):
    for i in range(len(all_text)-1):
        yield (container[i], container[i+1])

pairs = make_pairs(container)

ready_dict = {}

for word_1, word_2 in pairs:
    if word_1 in ready_dict.keys():
        ready_dict[word_1].append(word_2)
    else:
        ready_dict[word_1] = [word_2]

first_word = np.random.choice(container)

while first_word.islower():
    first_word = np.random.choice(container)

chain = [first_word]

limit_words = 250

for i in range(limit_words):
    chain.append(np.random.choice(ready_dict[chain[-1]]))
print(' '.join(chain))