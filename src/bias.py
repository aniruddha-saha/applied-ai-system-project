def detect_bias(songs):
    if not songs:
        return "No data"

    # handle dict or object
    genres = [
        s["genre"] if isinstance(s, dict) else s.genre
        for s in songs
    ]

    unique_genres = set(genres)

    # % of most common genre
    dominant = max(genres.count(g) for g in unique_genres)
    dominance_ratio = dominant / len(genres)

    if dominance_ratio > 0.8:
        return "Strong genre bias detected"
    elif dominance_ratio > 0.6:
        return "Moderate genre bias detected"
    else:
        return "No major bias detected"