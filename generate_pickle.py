"""
Script to generate data.pkl from All Electronics.csv
This replicates the logic from Untitled2.ipynb
"""
import pandas as pd
import numpy as np
from nltk.stem.porter import PorterStemmer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pickle
import nltk
import os

# Download NLTK data if not already downloaded
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    print("Downloading NLTK punkt tokenizer...")
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    print("Downloading NLTK stopwords...")
    nltk.download('stopwords', quiet=True)

print("Loading CSV file...")
electronics = pd.read_csv("All Electronics.csv")
print(f"Loaded {len(electronics)} rows")

print("Processing data...")
# Set display options
pd.set_option('display.max_colwidth', None)

# Check for duplicates
duplicates = electronics.duplicated().sum()
print(f"Found {duplicates} duplicates")

# Create keywords column
electronics['#keywords'] = electronics['name'].str.lower()

# Drop unnecessary columns
electronics.drop(['main_category', 'sub_category'], axis=1, inplace=True)

# Remove special characters from keywords
electronics['#keywords'] = electronics['#keywords'].str.replace(r'[^\w\d\s]', '', regex=True)

print("Applying stemming...")
# Stemming
stemmer = PorterStemmer()

def stemming(text):
    words = []
    for word in text.split(' '):
        words.append(stemmer.stem(word))
    return ' '.join(words)

electronics['#keywords'] = electronics['#keywords'].apply(stemming)

print("Creating vectorization...")
# Count Vectorization
cv = CountVectorizer(max_features=5000, stop_words='english', dtype=np.uint8)
cv.fit(electronics['#keywords'])
vector = cv.transform(electronics['#keywords']).toarray()

print(f"Vector shape: {vector.shape}")

print("Calculating cosine similarity (this may take a few minutes)...")
similarity = cosine_similarity(vector)
print(f"Similarity matrix shape: {similarity.shape}")

# Drop keywords column before saving
electronics.drop(['#keywords'], axis=1, inplace=True)

print("Saving pickle files...")
# Save similarity matrix
pickle.dump(similarity, open('similarity.pkl', 'wb'))
print("✓ Saved similarity.pkl")

# Save processed electronics data
pickle.dump(electronics, open('data.pkl', 'wb'))
print("✓ Saved data.pkl")

print(f"\n✓ Successfully generated pickle files!")
print(f"  - data.pkl ({len(electronics)} rows)")
print(f"  - similarity.pkl ({similarity.shape[0]}x{similarity.shape[1]} matrix)")
