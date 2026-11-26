#!/usr/bin/env python3

import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        coordinates = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )

        try:
            values = coordinates.split(",")

            if len(values) != 3:
                print("Invalid syntax")
                continue

            x = float(values[0])
            y = float(values[1])
            z = float(values[2])

            return (x, y, z)

        except ValueError as error:
            invalid_value = str(error).split("'")[1]
            print(f"Error on parameter '{invalid_value}': {error}")


def main() -> None:
    print("=== Game Coordinate System ===")

    print("Get a first set of coordinates")
    pos1 = get_player_pos()

    print("Got a first tuple:", pos1)
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")

    distance_center = math.sqrt(
        pos1[0] ** 2 + pos1[1] ** 2 + pos1[2] ** 2
    )
    print(f"Distance to center: {distance_center:.4f}")

    print("Get a second set of coordinates")
    pos2 = get_player_pos()

    distance = math.sqrt(
        (pos2[0] - pos1[0]) ** 2
        + (pos2[1] - pos1[1]) ** 2
        + (pos2[2] - pos1[2]) ** 2
    )

    print(f"Distance between the 2 sets of coordinates: {distance:.4f}")


if __name__ == "__main__":
    main()
