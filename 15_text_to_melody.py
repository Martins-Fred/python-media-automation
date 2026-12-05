"""15: Encode lowercase letters/spaces as MIDI notes and decode the JSON."""
import json
import string
from pathlib import Path
from media_helpers import OUTPUT, new_output, write_tones, parser, run

ALPHABET = string.ascii_lowercase + ' '
ENCODER = {letter: 48 + i for i, letter in enumerate(ALPHABET)}
DECODER = {note: letter for letter, note in ENCODER.items()}

def encode(text):
    """Take text; return unique MIDI notes, normalising letters to lowercase."""
    text = text.lower()
    if not text or any(letter not in ENCODER for letter in text):
        raise ValueError('Use a-z letters and spaces only; text cannot be empty')
    return [ENCODER[letter] for letter in text]

def decode(notes):
    """Take MIDI note integers; return the encoded lowercase text."""
    if not isinstance(notes, list) or not notes or any(type(n) is not int or n not in DECODER for n in notes):
        raise ValueError('Expected a nonempty list of MIDI integers from 48 to 74')
    return ''.join(DECODER[n] for n in notes)

def main():
    """Encode text to WAV/JSON, or decode previously saved JSON."""
    p = parser(__doc__)
    p.add_argument('text', nargs='?', default='hello python')
    p.add_argument('--decode', type=Path, help='Decode a notes JSON file, not the audio waveform')
    p.add_argument('--output', type=Path, default=OUTPUT / 'text_melody.wav')
    args = p.parse_args()
    if args.decode:
        print(decode(json.loads(args.decode.read_text(encoding='utf-8'))))
        return
    notes = encode(args.text)
    metadata = args.output.with_suffix('.json')
    if args.output.suffix.lower() != '.wav':
        raise ValueError('Output must have a .wav extension')
    new_output(metadata)
    print(write_tones([440 * 2 ** ((note - 69) / 12) for note in notes], args.output))
    metadata.write_text(json.dumps(notes), encoding='utf-8')
    print(f'Notes: {metadata}; decoded text: {decode(notes)}')

if __name__ == '__main__':
    run(main)
