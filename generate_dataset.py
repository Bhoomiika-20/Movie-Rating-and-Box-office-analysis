import pandas as pd
import numpy as np
import random
from datetime import datetime

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Number of movies to generate (70% Hollywood, 30% Bollywood)
num_hollywood = 4200
num_bollywood = 1800

# Genres
genres = ['Action', 'Comedy', 'Drama', 'Thriller', 'Horror', 'Romance', 
          'Sci-Fi', 'Adventure', 'Fantasy', 'Animation', 'Crime', 'Mystery']

# Bollywood-specific title components
bollywood_first_words = ['Dil', 'Kya', 'Kabhi', 'Jab', 'Tum', 'Hum', 'Aap', 'Mere', 
                        'Tera', 'Pyar', 'Mohabbat', 'Ishq', 'Prem', 'Dosti', 'Yaar',
                        'Dilwale', 'Dil', 'Raja', 'Rani', 'Badshah', 'Sultan', 'Veer',
                        'Aman', 'Arjun', 'Rohit', 'Priya', 'Kavya', 'Anjali', 'Radha']
bollywood_second_words = ['Ki', 'Ka', 'Ke', 'Se', 'Mein', 'Ko', 'Ne', 'Kaun', 'Kya',
                         'Kab', 'Kahan', 'Kyun', 'Aur', 'Ya', 'Bhi', 'To', 'Hi']
bollywood_titles = ['Dilwale', 'Dil', 'Pyar', 'Ishq', 'Mohabbat', 'Prem', 'Dosti',
                    'Yaarana', 'Dil', 'Jaan', 'Dil', 'Dhadakne', 'Do', 'Dil', 'Se',
                    'Kuch', 'Kuch', 'Hota', 'Hai', 'Kabhi', 'Khushi', 'Kabhi', 'Gham',
                    'Dil', 'To', 'Pagal', 'Hai', 'Kal', 'Ho', 'Naa', 'Ho', 'Veer-Zaara',
                    'Lagaan', 'Swades', 'Taare', 'Zameen', 'Par', '3', 'Idiots', 'PK',
                    'Dangal', 'Bajrangi', 'Bhaijaan', 'Sultan', 'Tiger', 'Zinda', 'Hai',
                    'War', 'Pathaan', 'Jawan', 'Gadar', '2', 'Brahmastra', 'RRR']

# Generate movie data
data = []

def generate_hollywood_movie():
    """Generate a Hollywood movie"""
    year = random.randint(1980, 2024)
    genre = random.choice(genres)
    rating = np.clip(np.random.normal(6.5, 1.5), 0, 10)
    
    base_budget = {
        'Action': 80, 'Adventure': 90, 'Sci-Fi': 100, 'Fantasy': 85,
        'Animation': 70, 'Horror': 15, 'Comedy': 40, 'Drama': 30,
        'Thriller': 35, 'Romance': 25, 'Crime': 35, 'Mystery': 30
    }
    budget = np.random.normal(base_budget.get(genre, 50), 20)
    budget = max(1, budget)
    
    runtime = random.randint(85, 180)
    
    years_ago = 2024 - year
    base_votes = max(1000, 50000 - (years_ago * 2000))
    votes = int(np.random.normal(base_votes, base_votes * 0.3))
    votes = max(100, votes)
    
    box_office_multiplier = {
        'Action': 3.5, 'Adventure': 4.0, 'Sci-Fi': 3.8, 'Fantasy': 3.6,
        'Animation': 4.2, 'Horror': 2.5, 'Comedy': 2.8, 'Drama': 1.8,
        'Thriller': 2.2, 'Romance': 2.0, 'Crime': 2.0, 'Mystery': 2.0
    }
    
    base_box_office = budget * box_office_multiplier.get(genre, 2.5)
    rating_multiplier = 0.5 + (rating / 10) * 1.0
    box_office = base_box_office * rating_multiplier * np.random.uniform(0.5, 1.5)
    box_office = max(0.1, box_office)
    
    success = 1 if (box_office > budget * 2.0 and rating > 6.0) else 0
    
    # Generate Hollywood title
    title_prefixes = ['The', 'A', 'An', '']
    title_words = ['Dark', 'Light', 'Final', 'First', 'Last', 'New', 'Old', 
                   'Secret', 'Hidden', 'Lost', 'Found', 'Rising', 'Falling',
                   'Eternal', 'Infinite', 'Ultimate', 'Legend', 'Myth', 'Quest',
                   'Journey', 'Return', 'Revenge', 'Awakening', 'Destiny']
    title_suffixes = ['War', 'Peace', 'Hope', 'Fear', 'Dream', 'Night', 'Day',
                     'Storm', 'Fire', 'Ice', 'Wind', 'Earth', 'Sky', 'Sea',
                     'City', 'Kingdom', 'Empire', 'Rebellion', 'Alliance']
    
    prefix = random.choice(title_prefixes)
    word1 = random.choice(title_words)
    word2 = random.choice(title_suffixes)
    
    if prefix:
        title = f"{prefix} {word1} {word2}"
    else:
        title = f"{word1} {word2}"
    
    if random.random() < 0.1:
        title += f" {random.randint(1, 5)}"
    
    return {
        'title': title,
        'genre': genre,
        'year': year,
        'rating': round(rating, 2),
        'budget': round(budget, 2),
        'box_office': round(box_office, 2),
        'runtime': runtime,
        'votes': votes,
        'success': success,
        'region': 'Hollywood'
    }

def generate_bollywood_movie():
    """Generate a Bollywood movie"""
    year = random.randint(1980, 2024)
    genre = random.choice(genres)
    rating = np.clip(np.random.normal(6.8, 1.3), 0, 10)  # Slightly higher average rating
    
    # Bollywood budgets are typically lower in USD but higher in local currency
    base_budget = {
        'Action': 15, 'Adventure': 18, 'Sci-Fi': 20, 'Fantasy': 16,
        'Animation': 12, 'Horror': 5, 'Comedy': 8, 'Drama': 6,
        'Thriller': 7, 'Romance': 5, 'Crime': 7, 'Mystery': 6
    }
    budget = np.random.normal(base_budget.get(genre, 10), 5)
    budget = max(1, budget)
    
    # Bollywood movies are typically longer (2.5-3 hours)
    runtime = random.randint(140, 200)
    
    years_ago = 2024 - year
    base_votes = max(500, 30000 - (years_ago * 1500))  # Fewer votes than Hollywood
    votes = int(np.random.normal(base_votes, base_votes * 0.3))
    votes = max(50, votes)
    
    # Bollywood box office multipliers (adjusted for different market)
    box_office_multiplier = {
        'Action': 4.5, 'Adventure': 5.0, 'Sci-Fi': 4.2, 'Fantasy': 4.0,
        'Animation': 3.5, 'Horror': 2.8, 'Comedy': 3.5, 'Drama': 2.5,
        'Thriller': 3.0, 'Romance': 3.2, 'Crime': 2.8, 'Mystery': 2.5
    }
    
    base_box_office = budget * box_office_multiplier.get(genre, 3.0)
    rating_multiplier = 0.6 + (rating / 10) * 1.0
    box_office = base_box_office * rating_multiplier * np.random.uniform(0.6, 1.8)
    box_office = max(0.1, box_office)
    
    success = 1 if (box_office > budget * 2.5 and rating > 6.0) else 0
    
    # Generate Bollywood title
    if random.random() < 0.3:
        # Use famous Bollywood title pattern
        title = random.choice(bollywood_titles)
        if random.random() < 0.2:
            title += f" {random.randint(1, 3)}"
    else:
        # Generate new Bollywood-style title
        word1 = random.choice(bollywood_first_words)
        word2 = random.choice(bollywood_second_words)
        word3 = random.choice(bollywood_first_words)
        if random.random() < 0.5:
            title = f"{word1} {word2} {word3}"
        else:
            title = f"{word1} {word3}"
    
    return {
        'title': title,
        'genre': genre,
        'year': year,
        'rating': round(rating, 2),
        'budget': round(budget, 2),
        'box_office': round(box_office, 2),
        'runtime': runtime,
        'votes': votes,
        'success': success,
        'region': 'Bollywood'
    }

# Generate Hollywood movies
for i in range(num_hollywood):
    data.append(generate_hollywood_movie())

# Generate Bollywood movies
for i in range(num_bollywood):
    data.append(generate_bollywood_movie())

# Create DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv('movie_data.csv', index=False)
print(f"Generated {len(df)} movies ({num_hollywood} Hollywood, {num_bollywood} Bollywood) and saved to movie_data.csv")
print(f"\nDataset Statistics:")
print(f"Total Movies: {len(df)}")
print(f"Average Rating: {df['rating'].mean():.2f}")
print(f"Total Box Office: ${df['box_office'].sum()/1000:.2f}B")
print(f"Success Rate: {(df['success'].sum() / len(df) * 100):.1f}%")
print(f"\nRegion Distribution:")
print(df['region'].value_counts())
print(f"\nGenre Distribution:")
print(df['genre'].value_counts())

