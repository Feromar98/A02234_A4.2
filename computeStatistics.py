"""Compute descriptive statistics from a file.

This script reads a file with one item per line (numbers), reports mean,
median, mode(s), variance, and standard deviation using basic algorithms
(no statistics library), and saves the results to
`StatisticsResults.txt`. Invalid lines are reported to the console and
skipped; processing continues. The elapsed time for processing is also
reported and written to the results file.

Usage:
    python computeStatistics.py datafile.txt
"""

from __future__ import annotations

import sys
import time
from math import sqrt
from typing import Dict, Iterable, List, Tuple


def parse_numbers_from_file(filename: str) -> Tuple[List[float], int]:
    """Read numbers from a file.

    Returns a tuple with the list of parsed numbers and the count of
    invalid lines encountered. Blank lines are ignored. Invalid numeric
    values generate an error message to stderr but do not stop
    processing.
    """
    numbers: List[float] = []
    invalid_count = 0

    with open(filename, "r", encoding="utf-8") as fh:
        for lineno, raw in enumerate(fh, start=1):
            line = raw.strip()
            if not line:
                continue
            try:
                value = float(line)
            except ValueError:
                print(f"Invalid numeric value at line {lineno}: '{line}'",
                      file=sys.stderr)
                invalid_count += 1
                continue
            numbers.append(value)

    return numbers, invalid_count


def compute_mean(numbers: Iterable[float]) -> float:
    total = 0.0
    count = 0
    for x in numbers:
        total += x
        count += 1
    if count == 0:
        raise ValueError("No numbers to compute mean")
    return total / count


def compute_median(numbers: List[float]) -> float:
    n = len(numbers)
    if n == 0:
        raise ValueError("No numbers to compute median")
    sorted_nums = sorted(numbers)
    mid = n // 2
    if n % 2 == 1:
        return sorted_nums[mid]
    return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2.0


def compute_mode(numbers: Iterable[float]) -> List[float]:
    counts: Dict[float, int] = {}
    for x in numbers:
        counts[x] = counts.get(x, 0) + 1
    if not counts:
        return []
    max_count = max(counts.values())
    if max_count == 1:
        return []  # no mode when all values are unique
    modes = [value for value, cnt in counts.items() if cnt == max_count]
    return sorted(modes)


def compute_variance_stdev(numbers: Iterable[float]) -> Tuple[float, float]:
    # Use sample variance (denominator n-1) when n > 1
    nums = list(numbers)
    n = len(nums)
    if n == 0:
        raise ValueError("No numbers to compute variance")
    mean_val = compute_mean(nums)
    if n == 1:
        return 0.0, 0.0
    ss = 0.0
    for x in nums:
        ss += (x - mean_val) ** 2
    variance = ss / (n - 1)
    stdev = sqrt(variance)
    return variance, stdev


def format_modes(modes: List[float]) -> str:
    if not modes:
        return "No mode"
    return ", ".join(f"{m:.6f}" for m in modes)


def save_results(filename: str, stats: Dict[str, object]) -> None:
    with open(filename, "w", encoding="utf-8") as fh:
        fh.write("Descriptive Statistics\n")
        fh.write("----------------------\n")
        fh.write(f"Count: {stats['count']}\n")
        fh.write(f"Mean: {stats['mean']:.6f}\n")
        fh.write(f"Median: {stats['median']:.6f}\n")
        fh.write(f"Mode: {stats['mode']}\n")
        fh.write(f"Variance: {stats['variance']:.6f}\n")
        fh.write(f"Std Dev: {stats['stdev']:.6f}\n")
        fh.write(f"Min: {stats['min']:.6f}\n")
        fh.write(f"Max: {stats['max']:.6f}\n")
        fh.write(f"Invalid lines: {stats['invalid_count']}\n")
        fh.write(f"Elapsed time (s): {stats['elapsed_time']:.6f}\n")


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python computeStatistics.py <fileWithData.txt>")
        return 1

    filename = sys.argv[1]

    start = time.perf_counter()

    try:
        numbers, invalid_count = parse_numbers_from_file(filename)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found", file=sys.stderr)
        return 1

    if not numbers:
        print("Error: No valid numeric data found in file.", file=sys.stderr)
        return 1

    count = len(numbers)
    mean_val = compute_mean(numbers)
    median_val = compute_median(numbers)
    modes = compute_mode(numbers)
    variance_val, stdev_val = compute_variance_stdev(numbers)
    min_val = min(numbers)
    max_val = max(numbers)

    end = time.perf_counter()
    elapsed = end - start

    stats = {
        "count": count,
        "mean": mean_val,
        "median": median_val,
        "mode": format_modes(modes),
        "variance": variance_val,
        "stdev": stdev_val,
        "min": min_val,
        "max": max_val,
        "invalid_count": invalid_count,
        "elapsed_time": elapsed,
    }

    # Print to console
    print("Descriptive Statistics")
    print("----------------------")
    print(f"Count: {count}")
    print(f"Mean: {mean_val:.6f}")
    print(f"Median: {median_val:.6f}")
    print(f"Mode: {stats['mode']}")
    print(f"Variance: {variance_val:.6f}")
    print(f"Std Dev: {stdev_val:.6f}")
    print(f"Min: {min_val:.6f}")
    print(f"Max: {max_val:.6f}")
    print(f"Invalid lines: {invalid_count}")
    print(f"Elapsed time (s): {elapsed:.6f}")

    # Save to file
    save_results("StatisticsResults.txt", stats)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

