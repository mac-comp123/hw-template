"""
Helper functions for the ngram_builder module.
"""


def find_longest_str(lst: list[tuple[tuple[str]] | int], num_items: int = None):
    max_len = 0
    count = 0
    for gram in lst:
        gram_len = 0
        for s in gram[0]:
            gram_len += len(s)

        if gram_len > max_len:
            max_len = gram_len

        count += 1
        if num_items is not None and count >= num_items:
            break

    return max_len
