def diversify_recommendations(recommendations, k=5, max_per_genre=2):
    diversified = []
    genre_count = {}

    # First pass: enforce diversity
    for song, score, explanation in recommendations:
        genre = song["genre"]

        if genre_count.get(genre, 0) < max_per_genre:
            diversified.append((song, score, explanation))
            genre_count[genre] = genre_count.get(genre, 0) + 1

    # Second pass: fill remaining slots (if needed)
    if len(diversified) < k:
        for rec in recommendations:
            if rec not in diversified:
                diversified.append(rec)
            if len(diversified) == k:
                break

    return diversified[:k]