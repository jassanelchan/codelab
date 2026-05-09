#!/usr/bin/env python3
"""Template for bioinformatics Python scripts."""

import argparse
import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)


def main():
    parser = argparse.ArgumentParser(description="Script description")
    parser.add_argument("input", help="Input file path")
    parser.add_argument("-o", "--output", default="output.txt", help="Output file path")
    args = parser.parse_args()

    logger.info(f"Processing: {args.input}")
    # Your analysis logic here


if __name__ == "__main__":
    main()
