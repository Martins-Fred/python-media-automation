"""12: Report the most frequent exact RGB pixel in an image."""
from pathlib import Path
from media_helpers import INPUT, dominant_colour, parser, run

def main():
    """Read an image path; print its dominant RGB tuple."""
    p = parser(__doc__)
    p.add_argument('image', nargs='?', type=Path, default=INPUT / 'images' / 'red.png')
    print(dominant_colour(p.parse_args().image))

if __name__ == '__main__':
    run(main)
