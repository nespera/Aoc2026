#!/usr/bin/env bash

# Run using ./common_product.sh input.txt

sort "$1" | uniq -c | sort | tail -3 | awk 'BEGIN {prod = 1} ; { prod = prod * $2 } END { print prod }'