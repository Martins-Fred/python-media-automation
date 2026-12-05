"""08: Turn a JSON palette into a PNG strip of coloured squares."""
import json
from pathlib import Path
from PIL import Image, ImageDraw
from media_helpers import INPUT, OUTPUT, new_output, parser, run

def save_swatch(colours, output, size=100):
    """Take RGB colours and square size; save a PNG strip."""
    if size <= 0 or not colours:
        raise ValueError('Use a positive size and at least one colour')
    for colour in colours:
        if len(colour) != 3 or any(type(n) is not int or not 0 <= n <= 255 for n in colour):
            raise ValueError('Palette entries must be three RGB integers from 0 to 255')
    image = Image.new('RGB', (size * len(colours), size))
    draw = ImageDraw.Draw(image)
    for i, colour in enumerate(colours):
        draw.rectangle((i * size, 0, (i + 1) * size - 1, size - 1), fill=tuple(colour))
    image.save(new_output(output), format='PNG')

def main():
    """Read a JSON palette and save its colour swatches."""
    p = parser(__doc__)
    p.add_argument('palette', nargs='?', type=Path, default=INPUT / 'palette.json')
    p.add_argument('--output', type=Path, default=OUTPUT / 'swatch.png')
    p.add_argument('--size', type=int, default=100)
    args = p.parse_args()
    save_swatch(json.loads(args.palette.read_text(encoding='utf-8')), args.output, args.size)
    print(args.output)

if __name__ == '__main__':
    run(main)
