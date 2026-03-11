"""
The script contain functions to build N-Gram models for a given English
sentences
"""

from hw4.ngram.src.helper_funs import find_longest_str
import random
import string


# TODO: define the build_ngram function below then remove this comment


def clean_words(text):
    """
    Takes in a string, splits it into words, and removes punctuation that occurs
    at the beginning or end of each word. It also handles "words" that are
    really hyphenated phrases: this--that by breaking them up and recursively
    removing any other punctuation. It returns a list of "cleaned" words.
    NOTE: it does not modify capitalization!
    """
    words = text.split()
    clean_words = []
    for w in words:
        new_w = w.strip(string.punctuation)
        new_word_list = [new_w]
        if '-' in new_w:
            extra_split = new_w.split("-")
            if len(extra_split) > 1:
                new_word_list = [s.strip(string.punctuation) for s in extra_split]
        if '.' in new_w:
            extra_split = new_w.split(".")
            if len(extra_split) > 1:
                new_word_list = [s.strip(string.punctuation) for s in extra_split]
        clean_words.extend(new_word_list)

    return clean_words


def print_model(n_gram_model, num_items=None):
    """
    Takes in an N-Gram model and sorts the contents so that the most frequent
    are first, and then it prints them in a nice-looking format.
    """
    list_form = list(n_gram_model.items())
    list_form.sort(reverse=True, key=lambda e: e[1])
    n = len(list_form[0][0])
    longest_gram = find_longest_str(list_form, num_items)
    gram_print_len = longest_gram + n + 1
    count = 0
    for entry in list_form:
        seq_str = ""
        for word in entry[0]:
            seq_str += word + ' '
        print(seq_str.ljust(gram_print_len, "."), entry[1])
        count += 1
        if num_items is not None and count >= num_items:
            break


def process_text(filename, n):
    """
    Takes in a filename, and it reads in the text and cleans the words,
    then builds an N-gram model from the text, and produces a set of unique
    words in the text
    """
    fil = open(filename)
    text = fil.read()
    words = clean_words(text)
    all_words = set(words)
    n_gram = build_ngram(words, n)
    return n_gram, all_words


def generate_random_text(seq_len, ngram, all_words):
    """
    Given how long a sequence to produce, and an ngram model, and a list of the
    unique words in the text, this generates random text, choosing the next word
    in the sequence at random, but weighted by the probability of that word
    appearing after the ones that come before it. The probability is estimated
    by the frequencies in the N-Gram model.
    """
    keys = list(ngram.keys())
    curr_key = list(random.choice(keys))
    result = []
    for val in curr_key:
        result.append(val)
    for i in range(seq_len):
        # print(result)
        next_item = weighted_random_select(curr_key, ngram, all_words)
        result.append(next_item)
        curr_key.pop(0)
        curr_key.append(next_item)
    return result


def weighted_random_select(key_seq, ngram, all_w):
    """
    This does "resampling" in statistical terms. It finds all the words that
    could follow the current sequence, based on the N-Gram model, and then it
    chooses a word from those at random, weighted by the frequency values.
    """
    total_freq = 0
    next_keys = []
    for item in all_w:
        new_key = key_seq[:]
        new_key.pop(0)
        new_key.append(item)
        tup_key = tuple(new_key)
        if tup_key in ngram:
            total_freq += ngram[tup_key]
            next_keys.append(tup_key)

    # Roulette-wheel selection among keys in next_keys
    pick_random = random.randint(1, total_freq)
    running_sum = 0
    index = 0
    poss_key = None
    while (pick_random > running_sum) and index < len(next_keys):
        running_sum += ngram.get(next_keys[index], 0)
        poss_key = next_keys[index]
        index = index + 1
    return poss_key[-1]


def text_test(txt, ngrams):
    print("Models for Text ".ljust(80, "="))
    print(txt)
    print()

    words_clean = clean_words(txt)
    print("Word after cleaning")
    print(words_clean)
    print()

    unique_words = set(words_clean)

    for n in ngrams:
        print(str(n) + "-gram model:")
        model = build_ngram(words_clean, n)
        print_model(model)
        print()

        print("Random Text")
        rand_text = generate_random_text(10, model, unique_words)
        rand_string = " ".join(rand_text)
        print(rand_string)
        print()


def file_test(file_path, ngrams):
    print(f"Models from {file_path} ".ljust(80, "="))
    print()

    for n in ngrams:
        print(str(n) + "-gram model:")
        model, unique_words = process_text(file_path, n)
        print_model(model, 10)
        print()

        print("Random Text")
        rand_text = generate_random_text(40, model, unique_words)
        rand_string = " ".join(rand_text)
        print(rand_string)
        print()


if __name__ == '__main__':
    text = 'That Sam-I-am! That Sam-I-am! I do not like that Sam-I-am!'
    text_test(text, [1, 2, 3, 4])

    print()
    file_test("../res/greenEggs.txt", [2, 4])

    print()
    file_test("../res/persuasion.txt", [2, 4])
