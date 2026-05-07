import string
import urllib.request

trigram_counter = {}
window = []

def process_word_trigram(word):
    global window
    word = word.strip(string.punctuation + string.whitespace).lower()
    if not word:
        return
    window.append(word)
    if len(window) == 3:
        count_trigram(tuple(window))
        window.pop(0)

def count_trigram(trigram):
    trigram_counter[trigram] = trigram_counter.get(trigram, 0) + 1

def run_gutenberg_test(url):
    """Fetches text from URL and processes it."""
    with urllib.request.urlopen(url) as response:
        for line in response:
            line_str = line.decode('utf-8')
            for word in line_str.split():
                process_word_trigram(word)

def print_top_results(n=5):
    sorted_trigrams = sorted(trigram_counter.items(), key=lambda x: x[1], reverse=True)
    print(f"{'Trigram':<20} | {'Count':<5}")
    print("-" * 28)
    for trigram, count in sorted_trigrams[:n]:
        print(f"{' '.join(trigram):<20} | {count:<5}")

successor_map = {}


def add_trigram(window):
    prefix = tuple(window[:2])
    successor = window[2]

    if prefix not in successor_map:
        successor_map[prefix] = [successor]
    else:
        successor_map[prefix].append(successor)
