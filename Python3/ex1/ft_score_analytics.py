#!/usr/bin/env python3

import sys


def main() -> None:
    print("=== Player Score Analytics ===")

    scores: list[int] = []

    for arg in sys.argv[1:]:
        try:
            score = int(arg)
            scores.append(score)
        except ValueError:
            print(f"Invalid parameter: '{arg}'")
    if len(scores) == 0:
        print("No scores provided. Usage: "
              "python3 ft_score_analytics.py <score1> <score2> ...")
        return

    total = sum(scores)
    average = round(total / len(scores), 1)
    high = max(scores)
    low = min(scores)

    print("Scores processed:", scores)
    print("Total players:", len(scores))
    print("Total score:", total)
    print("Average score:", average)
    print("High score:", high)
    print("Low score:", low)
    print("Score range:", high - low)


if __name__ == "__main__":
    main()
