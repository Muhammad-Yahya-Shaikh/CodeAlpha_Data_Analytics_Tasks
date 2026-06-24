import pandas as pd
import matplotlib.pyplot as plt

try:
    df = pd.read_csv("scraped_quotes.csv", encoding='latin1')
    print("✅ System: Data successfully loaded for Visualization!\n")
except FileNotFoundError:
    print("❌ Error: 'scraped_quotes.csv' file not found!")
    exit()

all_tags = []
for tags_str in df['Tags'].dropna():
    tags_list = [t.strip() for t in tags_str.split(',')]
    all_tags.extend(tags_list)

tags_df = pd.DataFrame(all_tags, columns=['Tag'])
top_tags = tags_df['Tag'].value_counts()

print("=" * 40)
print("📊 TOP 5 MOST USED TAGS IN DATA")
print("=" * 40)
print(top_tags.head(5))
print("=" * 40 + "\n")

print("🔄 Generating Data Visualization Chart...")

plt.figure(figsize=(10, 6))
top_tags.head(5).plot(kind='barh', color='mediumseagreen', edgecolor='black')

plt.title('Top 5 Most Popular Quote Tags (Task 3)', fontsize=14, fontweight='bold')
plt.xlabel('Count of Quotes', fontsize=12)
plt.ylabel('Tags / Topics', fontsize=12)
plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig("top_tags_visualization.png")
plt.show()