""" Python Program: Count Word Frequency in a String.
>>> Word Frequency means counting how many times each word appears in a given sentence or string."""

def word_frequency_count(text):
    words = text.split()

    frequency_count = {}

    for word in words:
        if word in frequency_count:
            frequency_count[word] += 1
        else:
            frequency_count[word] = 1

    return frequency_count

text = "python is easy and python is powerful"

result = word_frequency_count(text)

for word, count in result.items():
    print(word, ":", count)