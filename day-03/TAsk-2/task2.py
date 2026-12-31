from collections import Counter
import re

#loop way 
with open("day-03/TAsk-2/text.txt") as f:
 Text= f.read()
 words=Text.split()
counts={}
for w in words:
    counts[w]=counts.get(w,0)+1


print(counts)


# counter method

counts2= Counter(words)

print(counts2.most_common(2))
print(counts2["juice"])


print(counts2.most_common(10))


way_b= re.findall(r"[a-z]+", Text.lower())
print(way_b)

STOPWORDS = {"the", "is", "and", "a", "an", "to", "of", "in"}


filtered=[w for w in way_b if w not in STOPWORDS]

print(filtered)
clean_counts = Counter(filtered)
print("Clean Top 10:", clean_counts.most_common(10))