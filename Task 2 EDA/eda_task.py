import pandas as pd
import matplotlib.pyplot as plt

try:
    df = pd.read_csv("scraped_quotes.csv", encoding='latin1')
    print("✅ System: Data successfully loaded!\n")
except FileNotFoundError:
    print("❌ Error: 'scraped_quotes.csv' file not found! Please run Task 1 first.")
    exit()

print("=" * 40)
print("📊 DETECTING DATA STRUCTURE")
print("=" * 40)
print(f"Total Quotes (Rows): {df.shape[0]}")
print(f"Total Features (Columns): {df.shape[1]}")
print("Column Names:", df.columns.tolist())
print("\n--- First 3 Rows of Data ---")
print(df.head(3))
print("=" * 40 + "\n")

print("=" * 40)
print("📈 IDENTIFYING TRENDS: TOP AUTHORS")
print("=" * 40)
top_authors = df['Author'].value_counts()
print("Number of quotes per author (Top 5):")
print(top_authors.head(5))
print("=" * 40 + "\n")

print("=" * 40)
print("🔍 CHECKING FOR DATA ISSUES / ANOMALIES")
print("=" * 40)
missing_values = df.isnull().sum()
print("Missing values per column:")
print(missing_values)
print("=" * 40 + "\n")

print("🔄 Generating graph... Please check your screen.")

plt.figure(figsize=(10, 5))
top_authors.head(5).plot(kind='bar', color='darkorange', edgecolor='black')

plt.title('Top 5 Authors with Most Quotes (EDA Task 2)', fontsize=14, fontweight='bold')
plt.xlabel('Authors', fontsize=12)
plt.ylabel('Number of Quotes', fontsize=12)
plt.xticks(rotation=30, ha='right')
plt.tight_layout()

plt.savefig("top_authors_chart.png") 
plt.show()