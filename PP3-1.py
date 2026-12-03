final_rating = lambda x : round(((sum(x)-min(x)) /3) ,2)
print(final_rating([4.5,3.0,4.8,4.2]))
weekly_ratings = [
    [4.5, 3.0, 4.8, 4.2],
    [3.8, 4.1, 2.9, 4.4],
    [5.0, 4.9, 4.7, 3.5]
]

# Apply final_rating to every sublist using map()
result_iterator = map(final_rating, weekly_ratings)

# Convert the map object into a standard Python list
final_scores = list(result_iterator)
print(final_scores)