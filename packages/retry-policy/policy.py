def default_backoff(attempt):
    return min(2 ** attempt, 30)
