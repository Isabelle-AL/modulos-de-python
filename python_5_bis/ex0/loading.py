#!/usr/bin/env python3

import importlib
import importlib.util


def check_reagent(name: str) -> None:
    module = importlib.util.find_spec(name)

    if module is None:
        print(f"{name}: Missing")
        print(f"  pip: pip install {name}")
        print(f"  Poetry: poetry add {name}")
        return
    try:
        reagent = importlib.import_module(name)
        version = reagent.__version__
        print(f"{name}: Available (version {version})")
    except (ImportError, AttributeError):
        print(f"{name}: Could not be loaded")


def main() -> None:
    print("REAGENT STATUS: Loading reagents...")
    print("\nChecking dependencies:")

    check_reagent("pandas")
    check_reagent("numpy")

    print("\nDependency management:")
    print("pip: installs packages listed in requirements.txt")
    print("Poetry: manages dependencies in pyproject.toml")


if __name__ == "__main__":
    main()
