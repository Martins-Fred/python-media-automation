"""03: Save the ten most frequent words in a UTF-8 file to CSV."""
import csv
import re
from collections import Counter
from pathlib import Path
from media_helpers import INPUT, OUTPUT, new_output, parser, run

def word_counts(text):
    """Take text; return counts ignoring case, numbers and punctuation."""
    return Counter(re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)*", text.lower()))

def main():
    """Read UTF-8 text and write the top ten words to CSV."""
    p = parser(__doc__)
    p.add_argument('input', nargs='?', type=Path, default=INPUT / 'texts' / 'story.txt')
    p.add_argument('--output', type=Path, default=OUTPUT / 'word_frequency.csv')
    args = p.parse_args()
    counts = word_counts(args.input.read_text(encoding='utf-8'))
    with new_output(args.output).open('w', encoding='utf-8', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['word', 'count'])
        writer.writerows(sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:10])
    print(args.output)

if __name__ == '__main__':
    run(main)
