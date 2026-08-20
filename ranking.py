import heapq


def rank_results(scores):
    """
    Returns a list of (filename, score)
    sorted by highest score.
    """

    heap = []

    for filename, score in scores.items():
        heapq.heappush(heap, (-score, filename))

    results = []

    while heap:
        score, filename = heapq.heappop(heap)
        results.append((filename, -score))

    return results 