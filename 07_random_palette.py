"""07: Generate five related colours and save them to JSON."""
import colorsys
import json
import random
from pathlib import Path
from media_helpers import OUTPUT, new_output, parser, run

def make_palette(seed=None):
    """Take an optional seed; return five analogous RGB colours."""
    hue = random.Random(seed).random()
    return [tuple(round(c * 255) for c in colorsys.hsv_to_rgb((hue + offset) % 1, 0.65, 0.9))
            for offset in (-0.10, -0.05, 0, 0.05, 0.10)]

def main():
    """Read seed/output options and write a JSON palette."""
    p = parser(__doc__)
    p.add_argument('--seed', type=int)
    p.add_argument('--output', type=Path, default=OUTPUT / 'palette.json')
    args = p.parse_args()
    new_output(args.output).write_text(json.dumps(make_palette(args.seed), indent=2), encoding='utf-8')
    print(args.output)

if __name__ == '__main__':
    run(main)
