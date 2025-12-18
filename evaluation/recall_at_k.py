
def recall_at_k(preds, truth, k=10):
    return len(set(preds[:k]) & set(truth)) / len(truth)
