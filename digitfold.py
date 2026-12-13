"""Convert Persian and Arabic-Indic digits to ASCII or Persian without changing surrounding text."""

import argparse


def convert(text, persian=False):
    ascii_digits = "0123456789"
    fa = "۰۱۲۳۴۵۶۷۸۹"
    ar = "٠١٢٣٤٥٦٧٨٩"
    target = fa if persian else ascii_digits
    return text.translate(str.maketrans(ascii_digits + fa + ar, target * 3))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("text")
    parser.add_argument("--persian", action="store_true")
    args = parser.parse_args()
    print(convert(args.text, args.persian))


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError) as exc:
        raise SystemExit(str(exc)) from None
