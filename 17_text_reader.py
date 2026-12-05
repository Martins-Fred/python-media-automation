"""17: Speak a sentence using the installed offline speech engine."""
from media_helpers import parser, run

def speak(text, rate=170):
    """Take text and words per minute; speak through the default voice."""
    import pyttsx3
    if not text.strip() or rate <= 0:
        raise ValueError('Use nonempty text and a positive speech rate')
    engine = pyttsx3.init()
    try:
        engine.setProperty('rate', rate)
        engine.say(text)
        engine.runAndWait()
    finally:
        engine.stop()

def main():
    """Read text/rate and speak the sentence aloud."""
    p = parser(__doc__)
    p.add_argument('text', nargs='?', default='Hello! I am learning Python automation.')
    p.add_argument('--rate', type=int, default=170)
    args = p.parse_args()
    speak(args.text, args.rate)

if __name__ == '__main__':
    run(main)
