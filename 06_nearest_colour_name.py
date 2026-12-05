"""06: Find the nearest colour in a small named RGB palette."""
from media_helpers import parser, rgb, run

COLOURS = {'black': (0, 0, 0), 'white': (255, 255, 255), 'red': (255, 0, 0),
           'green': (0, 128, 0), 'blue': (0, 0, 255), 'yellow': (255, 255, 0),
           'orange': (255, 165, 0), 'purple': (128, 0, 128), 'grey': (128, 128, 128)}

def nearest_colour(colour):
    """Take RGB; return the name with the smallest squared RGB distance."""
    return min(COLOURS, key=lambda name: sum((a - b) ** 2 for a, b in zip(colour, COLOURS[name])))

def main():
    """Read an RGB triplet and print the nearest palette name."""
    p = parser(__doc__)
    p.add_argument('colour', nargs='?', type=rgb, default=(250, 120, 10))
    print(nearest_colour(p.parse_args().colour))

if __name__ == '__main__':
    run(main)
