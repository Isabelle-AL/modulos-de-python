#!/usr/bin/env python3

import sys
import site


def main() -> None:
    print("LABORATORY STATUS")

    in_venv = sys.prefix != sys.base_prefix

    print(f"Current Python: {sys.executable}")

    if in_venv:
        print("Virtual Environment: Detected")
        print(f"Environment Path: {sys.prefix}")
        print("SUCCESS: You are in an isolated environment!")

        print("\nReagent installation path:")
        for path in site.getsitepackages():
            print(path)
    else:
        print("Virtual Environment: None detected")
        print("WARNING: You are in the global environment!")
        print("\nGlobal reagent installation path:")
        for path in site.getsitepackages():
            print(path)
        print("\nTo seal the laboratory, run:")
        print("python3 -m venv lab_env")
        print("source lab_env/bin/activate")


if __name__ == "__main__":
    main()
