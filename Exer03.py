import string
import random
import urllib.request

BOOK_URL = "https://gutenberg.org"
successor_map = {}
window = []


def process_word(word):
    global window
    word = word.strip(string.punctuation + string.whitespace).lower()
    if not word:
        return

    window.append(word)

    if len(window) == 4:
        prefix = tuple(window[:3])
        successor = window[3]

        if prefix not in successor_map:
            successor_map[prefix] = []
        successor_map[prefix].append(successor)

        window.pop(0)


def build_model_from_url(url):
    """Fetch text from Project Gutenberg and process into the map."""
    print("Fetching text and building model...")
    try:
        with urllib.request.urlopen(url) as response:
            for line in response:
                line_str = line.decode('utf-8')
                for word in line_str.split():
                    process_word(word)
    except Exception as e:
        print(f"Error fetching the book: {e}")


def generate_text(word_count=50):
    if not successor_map:
        print("Successor map is empty.")
        return

    prefixes = list(successor_map.keys())
    current_state = random.choice(prefixes)

    output = list(current_state)

    for _ in range(word_count):
        # Explicitly default to an empty list to satisfy type checkers
        options = successor_map.get(current_state, [])

        if not options:
            break

        next_word = random.choice(options)
        output.append(next_word)

        current_state = tuple(output[-3:])

    print("\n--- Generated Text ---\n")
    print(" ".join(output) + "...")


if __name__ == "__main__":
    build_model_from_url(BOOK_URL)
    generate_text(60)

