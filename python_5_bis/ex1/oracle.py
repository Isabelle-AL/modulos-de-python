#!/usr/bin/env python3

import os
from dotenv import load_dotenv # type: ignore


def main() -> None:
    load_dotenv()

    mode = os.getenv("MATRIX_MODE", "development")
    database_url = os.getenv("DATABASE_URL") or "Not configured"
    api_key = os.getenv("API_KEY")
    log_level = os.getenv("LOG_LEVEL", "INFO")
    zion_endpoint = os.getenv("ZION_ENDPOINT", "Not configured")

    print("ORACLE STATUS: Reading the Matrix...")
    print(f"Matrix mode: {mode}")

    if mode == "development":
        print("Development configuration active.")
    elif mode == "production":
        print("Production configuration active.")
    else:
        print("WARNING: Unknown Matrix mode.")

    print(f"Database URL: {database_url}")
    print(f"API Key configured: {'Yes' if api_key else 'No'}")
    print(f"Log Level: {log_level}")
    print(f"Zion Endpoint: {zion_endpoint}")


if __name__ == "__main__":
    main()
