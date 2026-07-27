import argparse
from translator import Translator


def main():
    parser = argparse.ArgumentParser(description="Translate text using MarianMT models")
    parser.add_argument("--text", required=True, help="Text to translate")
    parser.add_argument("--src", default="en", help="Source language code (default: en)")
    parser.add_argument("--tgt", default="fr", help="Target language code (default: fr)")
    args = parser.parse_args()

    t = Translator(src=args.src, tgt=args.tgt)
    out = t.translate(args.text)
    print(out)


if __name__ == "__main__":
    main()
