"""19: Record a timestamped voice note from the default microphone."""
import math
import wave
from datetime import datetime
from pathlib import Path
from media_helpers import OUTPUT, new_output, parser, run

def record_note(output, seconds=5, rate=44100):
    """Take output/duration; record mono 16-bit microphone audio to WAV."""
    import sounddevice as sd
    if not math.isfinite(seconds) or not 0 < seconds <= 300:
        raise ValueError('Recording duration must be greater than 0 and at most 300 seconds')
    target = new_output(output)
    print(f'Recording for {seconds:g} seconds...')
    recording = sd.rec(max(1, int(seconds * rate)), samplerate=rate, channels=1, dtype='int16')
    sd.wait()
    with wave.open(str(target), 'wb') as audio:
        audio.setnchannels(1)
        audio.setsampwidth(2)
        audio.setframerate(rate)
        audio.writeframes(recording.astype('<i2').tobytes())
    return target

def main():
    """Read duration/output and record only when explicitly invoked."""
    p = parser(__doc__)
    p.add_argument('--seconds', type=float, default=5)
    filename = datetime.now().strftime('voice_%Y%m%d_%H%M%S_%f.wav')
    p.add_argument('--output', type=Path, default=OUTPUT / 'voice_notes' / filename)
    args = p.parse_args()
    print(record_note(args.output, args.seconds))

if __name__ == '__main__':
    run(main)
