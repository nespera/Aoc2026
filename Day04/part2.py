import sys

from barcodes import Barcode


def main():
    input_barcodes = [r.strip() for r in sys.stdin.readlines() if r.strip()]
    barcode = Barcode("".join(input_barcodes))
    print(barcode.instructions())

if __name__ == "__main__":
    main()