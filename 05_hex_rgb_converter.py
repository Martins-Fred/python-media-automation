"""05: Convert six-digit hex colours to RGB and back."""
import re
from media_helpers import parser, rgb, run

def hex_to_rgb(value):
    """Take optional-# six-digit hex; return an RGB tuple."""
    value = value.removeprefix('#')
    if not re.fullmatch(r'[0-9a-fA-F]{6}', value):
        raise ValueError('Use six hexadecimal digits, for example #FF8000')
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))

def rgb_to_hex(colour):
    """Take three RGB integers; return uppercase #RRGGBB."""
    if len(colour) != 3 or any(type(n) is not int or not 0 <= n <= 255 for n in colour):
        raise ValueError('RGB needs three integers from 0 to 255')
    return '#' + ''.join(f'{n:02X}' for n in colour)

def main():
    """Read one colour option and print the converted value."""
    p = parser(__doc__)
    group = p.add_mutually_exclusive_group()
    group.add_argument('--hex', dest='hex_value')
    group.add_argument('--rgb', type=rgb)
    args = p.parse_args()
    print(rgb_to_hex(args.rgb) if args.rgb is not None else hex_to_rgb(args.hex_value or '#FF8000'))

if __name__ == '__main__':
    run(main)
