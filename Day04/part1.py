import sys

from barcodes import Barcode


def main():
    input_barcodes = [r.strip() for r in sys.stdin.readlines() if r.strip()]
    barcodes = [Barcode(barcode) for barcode in input_barcodes]
    print(sum(barcode.instructions() for barcode in barcodes))

if __name__ == "__main__":
    main()