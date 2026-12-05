"""Shared file, colour and WAV helpers for the numbered exercises."""
import argparse
import math
import struct
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / 'samples' / 'input'
OUTPUT = ROOT / 'samples' / 'output'
IMAGE_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.bmp', '.webp'}
NOTES = {'C': 261.63, 'D': 293.66, 'E': 329.63, 'F': 349.23,
         'G': 392.00, 'A': 440.00, 'B': 493.88}

def parser(description):
    """Take a description; return an argument parser."""
    return argparse.ArgumentParser(description=description)

def files_in(folder, extensions=None):
    """Take a directory; return sorted non-hidden, non-symlink files."""
    folder = Path(folder)
    if not folder.is_dir():
        raise ValueError(f'Input folder does not exist: {folder}')
    return [p for p in sorted(folder.iterdir()) if p.is_file()
            and not p.name.startswith('.') and not p.is_symlink()
            and (extensions is None or p.suffix.lower() in extensions)]

def new_output(path):
    """Take a path; create its parent and refuse existing outputs."""
    path = Path(path)
    if path.exists():
        raise FileExistsError(f'Output already exists; choose another path: {path}')
    path.parent.mkdir(parents=True, exist_ok=True)
    return path

def rgb(value):
    """Take R,G,B text; return three validated integers."""
    try:
        result = tuple(int(part.strip()) for part in value.split(','))
    except ValueError as error:
        raise argparse.ArgumentTypeError('Use R,G,B, for example 255,128,0') from error
    if len(result) != 3 or any(not 0 <= n <= 255 for n in result):
        raise argparse.ArgumentTypeError('RGB needs three integers from 0 to 255')
    return result

def write_tones(frequencies, output, duration=0.3, rate=22050):
    """Take pitches in Hz; save mono 16-bit WAV and return its path."""
    frequencies = list(frequencies)
    if not frequencies or not math.isfinite(duration) or duration <= 0:
        raise ValueError('Supply notes and a positive finite duration')
    if any(not math.isfinite(f) or f < 0 or f >= rate / 2 for f in frequencies):
        raise ValueError('Frequency must be non-negative and below half the sample rate')
    output = new_output(output)
    frames = max(1, int(rate * duration))
    fade = max(1, min(int(rate * 0.01), frames // 2))
    with wave.open(str(output), 'wb') as audio:
        audio.setnchannels(1)
        audio.setsampwidth(2)
        audio.setframerate(rate)
        for frequency in frequencies:
            data = bytearray()
            for i in range(frames):
                envelope = min(1, i / fade, (frames - 1 - i) / fade)
                sample = int(8000 * envelope * math.sin(2 * math.pi * frequency * i / rate))
                data.extend(struct.pack('<h', sample))
            audio.writeframes(data)
    return output

def play_wav(path):
    """Take a mono 16-bit WAV; play through the default speaker."""
    import numpy as np
    import sounddevice as sd
    with wave.open(str(path), 'rb') as audio:
        data = np.frombuffer(audio.readframes(audio.getnframes()), dtype='<i2')
        sd.play(data, audio.getframerate())
        sd.wait()

def dominant_colour(path):
    """Take an image; count RGB pixels in a dictionary and return the mode."""
    from PIL import Image
    counts = {}
    with Image.open(path) as image:
        pixels = image.convert('RGB')
        data = pixels.get_flattened_data() if hasattr(pixels, 'get_flattened_data') else pixels.getdata()
        for pixel in data:
            counts[pixel] = counts.get(pixel, 0) + 1
    return max(counts, key=counts.get)

def colour_pitch(colour):
    """Take RGB; map average brightness linearly to 220 through 880 Hz."""
    return 220 + sum(colour) / (3 * 255) * 660

def run(main):
    """Run an entry point; report expected errors with a nonzero exit."""
    try:
        main()
    except (OSError, ValueError, RuntimeError, ImportError) as error:
        raise SystemExit(f'Error: {error}') from error
