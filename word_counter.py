#To ignore the punctuation and use lowercase
import re
# unique count + top frequent words
from collections import Counter

from pathlib import Path


def count_words(filepath: str, top_k: int = 5, save_report: bool = True):
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Error: file '{filepath}' not found.")
        return
    # Extract words (ignore punctuation, make lowercase)
    tokens = re.findall(r"\b\w+\b", text.lower(), flags=re.UNICODE)

    total = len(tokens)
    unique = len(set(tokens)) # Count without repetition
    freq = Counter(tokens).most_common(top_k) # Most frequent words

    print(f"Total words : {total}")
    print(f"Unique words: {unique}")
    print(f"Top {top_k} words:")
    for word, c in freq:
        print(f"  {word}: {c}")

    if save_report:
        out_path = Path("output.txt")
        with open(out_path, "w", encoding="utf-8") as out:
            out.write(f"File: {filepath}\n")
            out.write(f"Total words : {total}\n")
            out.write(f"Unique words: {unique}\n")
            out.write(f"Top {top_k} words:\n")
            for word, c in freq:
                out.write(f"  {word}: {c}\n")
        print(f"\nSaved summary to {out_path.resolve()}")

if __name__ == "__main__":
    file_path = input("Enter file path: ").strip()
    count_words(file_path)
