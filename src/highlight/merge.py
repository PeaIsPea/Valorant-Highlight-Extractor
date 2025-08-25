
from src.utils import merge_intervals

def merge_kills(timestamps, pre, post, merge_window):
    if not timestamps:
        return []
    return merge_intervals(timestamps, pre, post, merge_window)

