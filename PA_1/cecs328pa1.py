import csv
import time

# Your name as a comment at the top of your code.
# Student Name: [Insert Your Full Name Here]

def actor_movie_counts(last_watched_file, actors_file):

    # Step 1: Read the actors file and create a dictionary mapping movies to actors.
    start = time.time()
    actors_by_movie = {}
    try:
        with open(actors_file, 'r') as actors_file:
            reader = csv.DictReader(actors_file)
            for line in reader:
                movie = line['Movie']
                actor = line['Actor']
                if movie not in actors_by_movie:
                    actors_by_movie[movie] = []
                actors_by_movie[movie].append(actor)
    except FileNotFoundError:
        print(f"Error: The file '{actors_file}' was not found.")
        return
    except KeyError:
        print("Error: The 'actors' file is missing the required 'Movie' or 'Actor' columns.")
        return

    # Step 2: Read the last watched file and count actor occurrences.
    actor_counts = {}
    try:
        with open(last_watched_file, 'r', newline='', encoding='utf-8') as last_watched_file:
            reader = csv.DictReader(last_watched_file)
            for row in reader:
                movie = row['Movie']
                # The last watched file may reference a movie not in the actors file.
                if movie in actors_by_movie:
                    actors_in_movie = actors_by_movie[movie]
                    for actor in actors_in_movie:
                        if actor in actor_counts:
                            actor_counts[actor] += 1
                        else:
                            actor_counts[actor] = 1
    except FileNotFoundError:
        print(f"Error: The file '{last_watched_file}' was not found.")
        return
    except KeyError:
        print("Error: The 'last watched' file is missing the required 'Movie' column.")
        return
        
    # Step 3: Print the results, filtering out actors with 0 or 1 appearance.
    # The generated list doesn't need to be in any particular order.
    # Each row needs to be on a separate line.
    for actor, count in actor_counts.items():
        if count > 1:
            print(f"{actor}: {count}")
    end = time.time()
    print(f"Execution time: {end - start:.4f} seconds")