"""
Experiment 8: Text Visualization (Constitution of India)
Techniques:
1. Tag Cloud (Custom HTML/CSS generation)
2. Word Cloud (WordCloud library)
3. Text Scatter Plot (Frequency vs Word Rank)
4. Word Tree Sentence Filtering (Root word exploration)
"""

import os
import re
import random
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from collections import Counter

# Fallback text if raw text from PDF is not loaded
sample_constitution_text = """
WE, THE PEOPLE OF INDIA, having solemnly resolved to constitute India into a
SOVEREIGN SOCIALIST SECULAR DEMOCRATIC REPUBLIC and to secure to all its citizens:
JUSTICE, social, economic and political;
LIBERTY of thought, expression, belief, faith and worship;
EQUALITY of status and of opportunity; and to promote among them all
FRATERNITY assuring the dignity of the individual and the unity and integrity of the Nation;
IN OUR CONSTITUENT ASSEMBLY this twenty-sixth day of November, 1949, do HEREBY ADOPT,
ENACT AND GIVE TO OURSELVES THIS CONSTITUTION.
The state shall not deny to any person equality before the law or the equal protection
of the laws within the territory of India. The state shall ensure that citizens enjoy
fundamental rights and freedoms. The state may make special provision for women and children.
The state shall strive to promote the welfare of the people by securing and protecting
as effectively as it may a social order in which justice, social, economic and political,
shall inform all the institutions of national life.
"""

raw = sample_constitution_text

# 1. Text tokenization & word frequency counting
words = re.findall(r"[A-Za-z]+", raw.lower())
stopwords = {"the", "of", "and", "to", "in", "a", "is", "that", "this", "or", "for", "all", "its", "by", "as", "do"}
filtered_words = [w for w in words if w not in stopwords and len(w) > 2]
freq = Counter(filtered_words if filtered_words else words)

# 2. Tag Cloud – create HTML tag strings
top = dict(freq.most_common(100))
lo, hi = min(top.values()), max(top.values())
tags = []

for w in sorted(top):
    size = 14 + (top[w] - lo) / max(hi - lo, 1) * 56
    color = f"hsl({random.randint(0, 360)},65%,40%)"
    tags.append(f'<span style="font-size:{size:.1f}px; color:{color}; margin: 6px; display: inline-block;">{w}</span>')

html_content = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Tag Cloud - Constitution of India</title>
<style>
body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; padding: 40px; text-align: center; background: #fdfdfd; }}
.cloud {{ max-width: 800px; margin: auto; line-height: 2.2; border: 1px solid #ddd; padding: 30px; border-radius: 12px; background: white; }}
h2 {{ color: #333; }}
</style>
</head>
<body>
<h2>Tag Cloud – Constitution of India</h2>
<div class="cloud">
{' '.join(tags)}
</div>
</body>
</html>"""

with open("tag_cloud.html", "w", encoding="utf-8") as f:
    f.write(html_content)
print("Saved: tag_cloud.html")

# 3. Word Cloud
wc = WordCloud(
    width=1600,
    height=800,
    background_color="white",
    max_words=200,
    colormap="viridis",
    random_state=7
)
wc.generate_from_frequencies(freq)

plt.figure(figsize=(12, 6))
plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.title("Word Cloud – Constitution of India")
plt.tight_layout()
plt.show()

# 4. Text Scatter Plot – top 30 words
top_30 = freq.most_common(30)
plt.figure(figsize=(12, 6))
plt.scatter(range(len(top_30)), [n for w, n in top_30], color='purple', s=60, edgecolors='black')
plt.xticks(range(len(top_30)), [w for w, n in top_30], rotation=60, ha='right')
plt.xlabel("Words")
plt.ylabel("Frequency")
plt.title("Text Scatter Plot - Constitution of India")
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()

# 5. Word Tree – filter sentences containing root word
ROOT = "state"
flat = re.sub(r"\s+", " ", raw)
sents = [s.strip() for s in re.split(r"(?<=[.;])", flat)]
sents = [
    re.sub(r"[^A-Za-z0-9,-]", " ", s).lower()
    for s in sents
    if ROOT in s.lower() and len(s.split()) < 30
]
rows = [["Phrases"]] + [[s] for s in sents[:400]]

print(f"\nWord Tree phrases for root '{ROOT}':")
for r in rows:
    print(r)
