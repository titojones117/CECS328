import csv
import random
import string
import os

# Configuration
num_records = 1000000  # 10 million records
output_file = "last_watched_test_10mil.csv"

# Sample movies to choose from
movies = [
    "Pig", "Con Air", "Inception", "The Matrix", "Avatar",
    "Titanic", "Jurassic Park", "Interstellar", "Gladiator", "Joker"
]

# Function to generate random string names
def random_string(length=10):
    return ''.join(random.choices(string.ascii_letters, k=length))

# Function to check and append a number to the filename if it already exists
def get_unique_filename(base_filename):
    if not os.path.exists(base_filename):
        return base_filename

    # Find the next available filename with "-#" suffix
    i = 1
    while os.path.exists(f"{base_filename[:-4]}-{i}.csv"):
        i += 1
    
    return f"{base_filename[:-4]}-{i}.csv"

# Get a unique filename
output_file = get_unique_filename(output_file)

# Open CSV file for writing
with open(output_file, mode='w', newline='') as file:
    writer = csv.writer(file)
    # Write header
    writer.writerow(["UserID", "First Name", "Last Name", "Movie"])
    
    for user_id in range(1, num_records + 1):
        first_name = random_string(12)
        last_name = random_string(12)
        movie = random.choice(movies)
        writer.writerow([user_id, first_name, last_name, movie])

print(f"Generated {num_records} records in {output_file}")