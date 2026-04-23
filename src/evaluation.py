def reliability_score(songs):
    if not songs:
        return 0.0
    
    score = 1.0

    # 1. Not enough results
    if len(songs) < 3:
        score -= 0.3

    # 2. Genre diversity
    genres = [
        s["genre"] if isinstance(s, dict) else s.genre
        for s in songs
    ]
    if len(set(genres)) <= 2:
        score -= 0.2  # low diversity

    # 3. Weak top recommendation 
    # assume first song is best
    top_song = songs[0]

    energy = top_song["energy"] if isinstance(top_song, dict) else top_song.energy
    
    # crude check: extreme energy often unreliable match
    if energy < 0.2 or energy > 0.95:
        score -= 0.2

    return max(score, 0)