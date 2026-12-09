import re

paragraph = """
Data warehouses emerged in the 1980s–1990s to bring data from different business systems into a centralized, structured platform for 
reporting and decision-making. As data volumes and data types grew, Data Lakes became popular in the 2010s because they could store 
large amounts of raw structured, semi-structured, and unstructured data. The Data Lakehouse concept emerged around the late 2010s 
to combine the flexibility and scalability of Data Lakes with the reliability, governance, and analytics capabilities of Data 
Warehouses. Medallion Architecture became a popular way of organizing modern Lakehouse data into bronze, silver, and gold layers.
"""
paragraph = paragraph.lower()

# Extract words 
words = re.findall(r"\b[a-z0-9]+\b", paragraph)
word_count = {}

# Count the frequency of each word
for a in words:
    if a in word_count:
        word_count[a] += 1
    else:
        word_count[a] = 1

# Sort words 
sorted_words = sorted(word_count.items(), key=lambda x: (-x[1], x[0]))

print("Top 5 Most Frequent Words:")
for word, count in sorted_words[:5]:
    print(f"{word}: {count}")
