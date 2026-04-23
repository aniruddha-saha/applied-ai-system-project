def log_run(user_prefs, result):
    with open("logs.txt", "a") as f:
        f.write(f"{user_prefs} | {result['confidence']} | {result['bias']}\n")