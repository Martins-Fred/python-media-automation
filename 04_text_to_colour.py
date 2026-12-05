"""04: Build a dictionary of repeatable word colours."""
import hashlib
import json
import re
from pathlib import Path
from media_helpers import OUTPUT, new_output, parser, run

def text_colours(text):
    """Take text; map unique lowercase words to stable RGB tuples."""
    vocabulary = {}
    for word in re.findall(r"[^\W\d_]+", text.lower()):
        vocabulary[word] = tuple(hashlib.sha256(word.encode('utf-8')).digest()[:3])
    return vocabulary

def main():
    """Read a sentence and save its vocabulary as JSON."""
    p = parser(__doc__)
    p.add_argument('text', nargs='?', default='Python makes colourful automation')
    p.add_argument('--output', type=Path, default=OUTPUT / 'word_colours.json')
    args = p.parse_args()
    result = text_colours(args.text)
    new_output(args.output).write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(result)

if __name__ == '__main__':
    run(main)
